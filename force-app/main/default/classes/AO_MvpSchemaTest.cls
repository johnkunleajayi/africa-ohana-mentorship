@IsTest
private class AO_MvpSchemaTest {
    private static String hash(String body) {
        return EncodingUtil.convertToHex(Crypto.generateDigest('SHA-256', Blob.valueOf(body)));
    }
    private static Contact person(String name) {
        return [SELECT Id FROM Contact WHERE LastName = :name WITH SYSTEM_MODE LIMIT 1];
    }
    private static Programme__c programme() {
        return [SELECT Id FROM Programme__c WITH SYSTEM_MODE LIMIT 1];
    }
    private static Assignment__c assignment() {
        return [SELECT Id, Mentor__c, Mentee__c, Programme__c, Status__c FROM Assignment__c WITH SYSTEM_MODE LIMIT 1];
    }
    private static void reject(SObject record, String reason) {
        Database.SaveResult result = Database.insert(record, false, AccessLevel.SYSTEM_MODE);
        System.assertEquals(false, result.isSuccess(), reason);
        System.assertEquals(StatusCode.FIELD_CUSTOM_VALIDATION_EXCEPTION,
            result.getErrors()[0].getStatusCode(), reason);
    }
    @TestSetup
    static void fixtures() {
        Contact mentor = new Contact(LastName='Mentor', Is_Mentor__c=true,
            Mentor_Status__c='Approved', Mentor_Capacity__c=2,
            Adult_Attested_On__c=Date.today(), Adult_Attestation_Version__c='1');
        Contact mentee = new Contact(LastName='Mentee', Is_Mentee__c=true,
            Adult_Attested_On__c=Date.today(), Adult_Attestation_Version__c='1');
        Contact outsider = new Contact(LastName='Outsider');
        insert as system new List<Contact>{mentor,mentee,outsider};
        Programme__c programme = new Programme__c(Public_Title__c='Synthetic MVP',
            Delivery_Model__c='Continuous', Status__c='Open');
        insert as system programme;
        insert as system new List<Enrollment__c>{
            new Enrollment__c(Person__c=mentor.Id, Programme__c=programme.Id,
                Role__c='Mentor', Status__c='Active',
                Scope_Key__c=mentor.Id+'|'+programme.Id+'|Mentor'),
            new Enrollment__c(Person__c=mentee.Id, Programme__c=programme.Id,
                Role__c='Mentee', Status__c='Active',
                Scope_Key__c=mentee.Id+'|'+programme.Id+'|Mentee')
        };
        insert as system new Assignment__c(Mentor__c=mentor.Id,Mentee__c=mentee.Id,
            Programme__c=programme.Id, Status__c='Reserved',
            Reserved_Until__c=System.now().addDays(1),Command_Key__c='fixture-assignment',
            Open_Pair_Key__c=programme.Id+'|'+mentor.Id+'|'+mentee.Id);
        insert as system new Agreement_Version__c(Purpose__c='Mentorship',Version__c='1',
            Body__c='Synthetic terms',Content_Hash__c=hash('Synthetic terms'),
            Status__c='Published',Effective_From__c=Date.today());
        insert as system new Goal__c(Assignment__c=assignment().Id,Mentee__c=mentee.Id,
            Title__c='Synthetic goal',Status__c='Active',Visibility__c='Shared',Progress__c=10);
    }
    @IsTest static void requiredFieldsAndDateRules() {
        reject(new Programme__c(), 'Required programme fields');
        reject(new Programme__c(Public_Title__c='Cohort',Delivery_Model__c='Cohort'), 'Cohort dates');
        reject(new Programme__c(Public_Title__c='Bad dates',Delivery_Model__c='Continuous',
            Start_Date__c=Date.today(),End_Date__c=Date.today().addDays(-1)), 'Date ordering');
        reject(new Contact(LastName='Bad cap',Mentor_Capacity__c=-1), 'Negative capacity');
        reject(new Contact(LastName='Bad attestation',Adult_Attested_On__c=Date.today()), 'Attestation pair');
    }
    @IsTest static void enrollmentKeysEligibilityAndUniqueness() {
        Id who=person('Outsider').Id; Id scope=programme().Id;
        reject(new Enrollment__c(Person__c=who,Programme__c=scope,Role__c='Mentee',
            Scope_Key__c='forged'), 'Canonical scope');
        reject(new Enrollment__c(Person__c=who,Programme__c=scope,Role__c='Mentee',
            Scope_Key__c=who+'|'+scope+'|Mentee',Status__c='Active'), 'Adult eligibility');
        Id mentor=person('Mentor').Id;
        Database.SaveResult duplicate=Database.insert(new Enrollment__c(Person__c=mentor,
            Programme__c=scope,Role__c='Mentor',Scope_Key__c=mentor+'|'+scope+'|Mentor'),false,AccessLevel.SYSTEM_MODE);
        System.assertEquals(false,duplicate.isSuccess());
        System.assertEquals(StatusCode.DUPLICATE_VALUE,duplicate.getErrors()[0].getStatusCode());
    }
    @IsTest static void applicationDecisionsAndPublication() {
        Id mentor=person('Mentor').Id;
        reject(new Mentor_Application__c(Applicant__c=mentor,Status__c='Approved',
            Submitted_On__c=System.now()), 'Decision evidence');
        reject(new Public_Mentor__c(Source_Contact__c=mentor,Publication_Key__c=mentor,
            Publication_Status__c='Published'), 'Publish completeness');
        Public_Mentor__c profile=new Public_Mentor__c(Source_Contact__c=mentor,
            Publication_Key__c=mentor,Publication_Status__c='Published',Public_Name__c='Synthetic Mentor',
            Public_Slug__c='synthetic-mentor',Consent_Version__c='1',Valid_Until__c=System.now().addDays(1));
        insert as system profile;
        profile.Valid_Until__c=System.now().addDays(-1);
        System.assertEquals(false,Database.update(profile,false,AccessLevel.SYSTEM_MODE).isSuccess());
    }
    @IsTest static void requestAndAssignmentSafety() {
        Id mentee=person('Mentee').Id; Id scope=programme().Id;
        reject(new Match_Request__c(Requester__c=mentee,Preferred_Mentor__c=mentee,
            Programme__c=scope,Command_Key__c='self',Open_Request_Key__c=mentee+'|'+scope), 'Self request');
        Assignment__c same=assignment(); same.Id=null; same.Mentor__c=mentee;
        same.Command_Key__c='self-assignment'; same.Reserved_Until__c=System.now().addDays(1);
        same.Open_Pair_Key__c=scope+'|'+mentee+'|'+mentee;
        reject(same,'Self assignment');
        Assignment__c active=assignment(); active.Status__c='Active';
        System.assertEquals(false,Database.update(active,false,AccessLevel.SYSTEM_MODE).isSuccess(), 'Acceptance evidence');
    }
    @IsTest static void agreementTextHashAndRetirement() {
        reject(new Agreement_Version__c(Purpose__c='ServiceTerms',Version__c='bad',
            Status__c='Published',Effective_From__c=Date.today(),Body__c='Text',Content_Hash__c='bad'), 'Hash');
        reject(new Agreement_Version__c(Purpose__c='ServiceTerms',Version__c='empty',
            Status__c='Published',Effective_From__c=Date.today(),Content_Hash__c=hash('')), 'Body');
        Agreement_Version__c agreement=[SELECT Id,Status__c FROM Agreement_Version__c WITH SYSTEM_MODE LIMIT 1];
        agreement.Body__c='Rewritten'; agreement.Content_Hash__c=hash('Rewritten');
        System.assertEquals(false,Database.update(agreement,false,AccessLevel.SYSTEM_MODE).isSuccess(), 'Immutable content');
        agreement=[SELECT Id,Status__c FROM Agreement_Version__c WITH SYSTEM_MODE LIMIT 1];
        agreement.Status__c='Draft';
        System.assertEquals(false,Database.update(agreement,false,AccessLevel.SYSTEM_MODE).isSuccess(), 'Cannot unpublish to draft');
        agreement.Status__c='Retired'; update as system agreement;
        System.assertEquals(false,Database.delete(agreement,false,AccessLevel.SYSTEM_MODE).isSuccess(), 'No evidence deletion');
        Agreement_Version__c draft=new Agreement_Version__c(Purpose__c='ServiceTerms',Version__c='draft');
        insert as system draft; delete as system draft;
    }
    @IsTest static void acceptanceScopeAndAppendOnly() {
        Agreement_Version__c agreement=[SELECT Id,Content_Hash__c FROM Agreement_Version__c WITH SYSTEM_MODE LIMIT 1];
        Id mentee=person('Mentee').Id;
        Acceptance__c event=new Acceptance__c(Person__c=mentee,Version__c=agreement.Id,
            Action__c='Accept',Accepted_At__c=System.now(),Content_Hash__c=agreement.Content_Hash__c,
            Event_Key__c='consent',Assignment__c=assignment().Id);
        insert as system event;
        event.Action__c='Withdraw';
        System.assertEquals(false,Database.update(event,false,AccessLevel.SYSTEM_MODE).isSuccess(),'Append only');
        event.Id=null; event.Event_Key__c='two-scopes'; event.Subject_Contact__c=mentee;
        reject(event,'Exactly one scope');
    }
    @IsTest static void goalVisibilityProgressAndBulkUpdates() {
        Goal__c goal=[SELECT Id,Mentee__c FROM Goal__c WITH SYSTEM_MODE LIMIT 1];
        List<Goal_Update__c> updates=new List<Goal_Update__c>();
        for(Integer i=0;i<200;i++) {
            updates.add(new Goal_Update__c(Goal__c=goal.Id,Author__c=goal.Mentee__c,
                Recorded_At__c=System.now(),Progress__c=50,Event_Key__c='update-'+i));
        }
        Test.startTest(); insert as system updates; Test.stopTest();
        System.assertEquals(200,[SELECT COUNT() FROM Goal_Update__c WITH SYSTEM_MODE]);
        updates[0].Progress__c=60;
        System.assertEquals(false,Database.update(updates[0],false,AccessLevel.SYSTEM_MODE).isSuccess(),'Append only');
        reject(new Goal_Update__c(Goal__c=goal.Id,Author__c=goal.Mentee__c,
            Recorded_At__c=System.now(),Progress__c=101,Event_Key__c='bad-progress'),'Progress range');
        reject(new Goal_Update__c(Goal__c=goal.Id,Author__c=person('Outsider').Id,
            Recorded_At__c=System.now(),Progress__c=5,Event_Key__c='outsider'),'Author');
    }
    @IsTest static void auditAndDeliveryInvariants() {
        Audit_Event__c audit=new Audit_Event__c(Resource_Type__c='Assignment',
            Resource_Key__c='synthetic',Actor_Key__c='test',Action__c='Created',Correlation_Key__c='unit');
        insert as system audit; audit.Action__c='Rewritten';
        System.assertEquals(false,Database.update(audit,false,AccessLevel.SYSTEM_MODE).isSuccess(),'Audit append-only');
        reject(new Delivery_Intent__c(Resource_Type__c='Assignment',Resource_Key__c='synthetic',
            Recipient_Contact__c=person('Mentee').Id,Purpose__c='Test',Channel__c='Email',
            Dedupe_Key__c='test-delivery',Status__c='Claimed'),'Lease');
    }
    @IsTest static void restrictedPicklistsAndRelationshipImmutability() {
        Programme__c programme=programme();
        programme.Status__c='Invented';
        System.assertEquals(false,Database.update(programme,false,AccessLevel.SYSTEM_MODE).isSuccess(),'Restricted picklist');
        Enrollment__c enrollment=[SELECT Id,Person__c FROM Enrollment__c WHERE Role__c='Mentee' WITH SYSTEM_MODE LIMIT 1];
        enrollment.Person__c=person('Outsider').Id;
        System.assertEquals(false,Database.update(enrollment,false,AccessLevel.SYSTEM_MODE).isSuccess(),'Immutable identity');
    }
}
