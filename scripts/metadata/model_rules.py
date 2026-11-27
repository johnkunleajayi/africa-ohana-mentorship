"""Declarative single-record integrity; transactional services remain later scope."""
from model_fields import FIELDS

RULES = {}

def add(obj, name, formula, message):
    RULES.setdefault(obj, []).append((name, formula, message))

def required(obj, *names):
    expression = ','.join(f'ISBLANK(TEXT({n}__c))' if FIELDS[obj][n]['type'] == 'Picklist'
                          else f'ISBLANK({n}__c)' for n in names)
    add(obj, 'AO_Required_Fields', f'OR({expression})', 'Complete the required fields for this record.')

def nonnegative(obj, *names):
    add(obj, 'AO_Nonnegative_Values', 'OR('+','.join(f'{n}__c < 0' for n in names)+')',
        'Capacity, counts and limits cannot be negative.')

def immutable_links(obj, *names):
    add(obj, 'AO_Immutable_Relationships', 'AND(NOT(ISNEW()),OR('+','.join(f'ISCHANGED({n}__c)' for n in names)+'))',
        'Identity and scope relationships cannot be changed; create a new scoped record.')

required('Programme__c', 'Public_Title','Delivery_Model','Status')
nonnegative('Programme__c','Participant_Limit','Default_Mentor_Capacity')
add('Programme__c','AO_Date_Order',
    'OR(AND(NOT(ISBLANK(End_Date__c)),NOT(ISBLANK(Start_Date__c)),End_Date__c <= Start_Date__c),AND(NOT(ISBLANK(Enrollment_End__c)),NOT(ISBLANK(Enrollment_Start__c)),Enrollment_End__c < Enrollment_Start__c))',
    'Programme end must follow start; enrolment end cannot precede start.')
add('Programme__c','AO_Cohort_Dates','AND(ISPICKVAL(Delivery_Model__c,"Cohort"),OR(ISBLANK(Start_Date__c),ISBLANK(End_Date__c)))',
    'Cohort deliveries require start and end dates.')
add('Programme__c','AO_Immutable_Delivery_Model','AND(NOT(ISNEW()),ISCHANGED(Delivery_Model__c))',
    'A delivery model cannot be changed after creation.')

nonnegative('Contact','Mentor_Capacity')
add('Contact','AO_Attestation_Consistency','OR(AND(NOT(ISBLANK(Adult_Attested_On__c)),ISBLANK(Adult_Attestation_Version__c)),AND(ISBLANK(Adult_Attested_On__c),NOT(ISBLANK(Adult_Attestation_Version__c))),Adult_Attested_On__c > TODAY())',
    'Adult attestation needs a date and version; its date cannot be in the future.')
add('Contact','AO_Approved_Mentor_Profile','AND(ISPICKVAL(Mentor_Status__c,"Approved"),OR(NOT(Is_Mentor__c),ISBLANK(Mentor_Capacity__c),ISBLANK(Adult_Attested_On__c)))',
    'An approved mentor needs mentor capability, a capacity and adult attestation.')

required('Enrollment__c','Person','Programme','Role','Status','Scope_Key','Record_Version')
immutable_links('Enrollment__c','Person','Programme','Role')
nonnegative('Enrollment__c','Programme_Mentor_Cap')
add('Enrollment__c','AO_Scope_Key','Scope_Key__c <> CASESAFEID(Person__c) & "|" & CASESAFEID(Programme__c) & "|" & TEXT(Role__c)',
    'Enrollment scope key must match its person, programme and role.')
add('Enrollment__c','AO_Active_Adult','AND(ISPICKVAL(Status__c,"Active"),ISBLANK(Person__r.Adult_Attested_On__c))',
    'An active enrolment requires adult attestation.')
add('Enrollment__c','AO_Mentor_Eligibility','AND(ISPICKVAL(Role__c,"Mentor"),OR(ISPICKVAL(Status__c,"Eligible"),ISPICKVAL(Status__c,"Active")),NOT(ISPICKVAL(Person__r.Mentor_Status__c,"Approved")))',
    'Eligible or active mentor enrolments require an approved mentor.')
add('Enrollment__c','AO_Mentor_Cap_Only','AND(ISPICKVAL(Role__c,"Mentee"),NOT(ISBLANK(Programme_Mentor_Cap__c)))',
    'A mentor capacity override belongs only to mentor enrolments.')

required('Mentor_Application__c','Applicant','Status','Submission_Version')
immutable_links('Mentor_Application__c','Applicant')
add('Mentor_Application__c','AO_Decision_Evidence','AND(OR(ISPICKVAL(Status__c,"Approved"),ISPICKVAL(Status__c,"Rejected")),OR(ISBLANK(Reviewer__c),ISBLANK(Decided_On__c),AND(ISPICKVAL(Status__c,"Rejected"),ISBLANK(Decision_Reason__c))))',
    'A decision requires reviewer/date; rejection also requires a reason.')
add('Mentor_Application__c','AO_Submission_Date','AND(NOT(ISPICKVAL(Status__c,"Draft")),NOT(ISPICKVAL(Status__c,"Withdrawn")),ISBLANK(Submitted_On__c))',
    'A submitted application requires its submission timestamp.')

required('Public_Mentor__c','Source_Contact','Publication_Status','Publication_Key')
immutable_links('Public_Mentor__c','Source_Contact')
add('Public_Mentor__c','AO_Publication_Key','Publication_Key__c <> CASESAFEID(Source_Contact__c)',
    'Publication key must match the private source Contact.')
add('Public_Mentor__c','AO_Publication_Guards',
    'AND(ISPICKVAL(Publication_Status__c,"Published"),OR(NOT(ISPICKVAL(Source_Contact__r.Mentor_Status__c,"Approved")),ISBLANK(Public_Name__c),ISBLANK(Public_Slug__c),ISBLANK(Consent_Version__c),ISBLANK(Valid_Until__c),Valid_Until__c <= NOW()))',
    'Publication requires approved mentor, public name/slug, consent version and future expiry.')
add('Public_Mentor__c','AO_Slug_Format','AND(NOT(ISBLANK(Public_Slug__c)),NOT(REGEX(Public_Slug__c,"[a-z0-9]+(-[a-z0-9]+)*")))',
    'Use a lowercase hyphen-separated public slug.')

required('Match_Request__c','Requester','Programme','Status','Command_Key','Record_Version')
immutable_links('Match_Request__c','Requester','Programme')
add('Match_Request__c','AO_No_Self_Request','AND(NOT(ISBLANK(Preferred_Mentor__c)),Requester__c = Preferred_Mentor__c)',
    'A participant cannot request themselves as mentor.')
REQUEST_OPEN='OR(ISPICKVAL(Status__c,"Submitted"),ISPICKVAL(Status__c,"Reviewing"),ISPICKVAL(Status__c,"Proposed"))'
add('Match_Request__c','AO_Open_Request_Key',f'IF({REQUEST_OPEN},Open_Request_Key__c <> CASESAFEID(Requester__c) & "|" & CASESAFEID(Programme__c),NOT(ISBLANK(Open_Request_Key__c)))',
    'Open requests require a canonical active key; terminal requests must clear it.')

required('Assignment__c','Mentor','Mentee','Programme','Status','Command_Key','Record_Version')
immutable_links('Assignment__c','Mentor','Mentee','Programme','Request')
add('Assignment__c','AO_No_Self_Assignment','Mentor__c = Mentee__c','Mentor and mentee must be different people.')
ASSIGN_OPEN='NOT(OR(ISPICKVAL(Status__c,"Completed"),ISPICKVAL(Status__c,"Declined"),ISPICKVAL(Status__c,"Cancelled"),ISPICKVAL(Status__c,"Expired")))'
add('Assignment__c','AO_Open_Pair_Key',f'IF({ASSIGN_OPEN},Open_Pair_Key__c <> CASESAFEID(Programme__c) & "|" & CASESAFEID(Mentor__c) & "|" & CASESAFEID(Mentee__c),NOT(ISBLANK(Open_Pair_Key__c)))',
    'Live assignments require their canonical pair key; closed assignments must clear it.')
add('Assignment__c','AO_Reservation_Expiry','AND(OR(ISPICKVAL(Status__c,"Reserved"),ISPICKVAL(Status__c,"AwaitingAcceptance"),ISPICKVAL(Status__c,"AwaitingApproval")),OR(ISBLANK(Reserved_Until__c),Reserved_Until__c <= NOW()))',
    'A proposal requires a future reservation expiry.')
add('Assignment__c','AO_Activation_Evidence','AND(OR(ISPICKVAL(Status__c,"Active"),ISPICKVAL(Status__c,"Paused")),OR(ISBLANK(Mentor_Accepted_On__c),ISBLANK(Mentee_Accepted_On__c),ISBLANK(Started_On__c),AND(Programme__r.Coordinator_Approval_Required__c,ISBLANK(Coordinator_Approved_On__c)),NOT(ISPICKVAL(Mentor__r.Mentor_Status__c,"Approved")),ISBLANK(Mentee__r.Adult_Attested_On__c)))',
    'Activation requires accepted parties, start, approved mentor, adult mentee and configured coordinator approval.')
add('Assignment__c','AO_Request_Scope','AND(NOT(ISBLANK(Request__c)),OR(Request__r.Programme__c <> Programme__c,Request__r.Requester__c <> Mentee__c))',
    'The originating request must belong to this programme and mentee.')
add('Assignment__c','AO_Closure_Date',f'AND(NOT({ASSIGN_OPEN}),ISBLANK(Closed_On__c))','Closed assignments require a closure timestamp.')

required('Agreement_Version__c','Purpose','Version','Status')
add('Agreement_Version__c','AO_Published_Evidence','AND(NOT(ISPICKVAL(Status__c,"Draft")),OR(ISBLANK(Content_Hash__c),ISBLANK(Effective_From__c)))',
    'A published or retired agreement requires content hash and effective date.')

required('Acceptance__c','Person','Version','Action','Accepted_At','Content_Hash','Event_Key')
add('Acceptance__c','AO_Exactly_One_Scope','IF(ISBLANK(Assignment__c),0,1)+IF(ISBLANK(Enrollment__c),0,1)+IF(ISBLANK(Subject_Contact__c),0,1) <> 1',
    'Acceptance requires exactly one assignment, enrollment or subject scope.')
add('Acceptance__c','AO_Acceptance_Party','OR(AND(NOT(ISBLANK(Assignment__c)),Person__c <> Assignment__r.Mentor__c,Person__c <> Assignment__r.Mentee__c),AND(NOT(ISBLANK(Enrollment__c)),Person__c <> Enrollment__r.Person__c),AND(NOT(ISBLANK(Subject_Contact__c)),Person__c <> Subject_Contact__c))',
    'The acceptor must be a party to the selected scope.')
add('Acceptance__c','AO_Version_Evidence','OR(Content_Hash__c <> Version__r.Content_Hash__c,Accepted_At__c > NOW(),AND(ISPICKVAL(Action__c,"Accept"),OR(NOT(ISPICKVAL(Version__r.Status__c,"Published")),Version__r.Effective_From__c > TODAY())))',
    'Acceptance must reference matching, currently published effective evidence; timestamps cannot be future.')

required('Goal__c','Assignment','Mentee','Status','Visibility','Title','Record_Version')
immutable_links('Goal__c','Assignment','Mentee')
add('Goal__c','AO_Goal_Mentee','Mentee__c <> Assignment__r.Mentee__c','Goal subject must match the assignment mentee.')
for obj in ['Goal__c','Goal_Update__c']:
    add(obj,'AO_Progress_Range','OR(Progress__c < 0,Progress__c > 100)','Progress must be between 0 and 100.')
add('Goal__c','AO_Achieved_Progress','AND(ISPICKVAL(Status__c,"Achieved"),Progress__c <> 100)',
    'An achieved goal must have 100 percent progress.')
required('Goal_Update__c','Author','Recorded_At','Progress','Event_Key')
add('Goal_Update__c','AO_Update_Author','AND(Author__c <> Goal__r.Mentee__c,OR(Author__c <> Goal__r.Assignment__r.Mentor__c,ISPICKVAL(Goal__r.Visibility__c,"Self")))',
    'Only the subject, or mentor for a shared goal, can author an update.')

for obj in ['Acceptance__c','Goal_Update__c','Audit_Event__c']:
    add(obj,'AO_Append_Only','NOT(ISNEW())','This evidence is append-only; record a new event/correction.')
required('Audit_Event__c','Resource_Type','Resource_Key','Actor_Key','Action','Correlation_Key')
required('Delivery_Intent__c','Resource_Type','Resource_Key','Recipient_Contact','Purpose','Channel','Dedupe_Key','Status','Attempt_Count')
nonnegative('Delivery_Intent__c','Attempt_Count')
immutable_links('Delivery_Intent__c','Recipient_Contact','Resource_Type','Resource_Key','Purpose','Channel','Dedupe_Key')
add('Delivery_Intent__c','AO_Lease_Required','AND(ISPICKVAL(Status__c,"Claimed"),ISBLANK(Lease_Until__c))','Claimed work requires a lease expiry.')
add('Delivery_Intent__c','AO_Retry_Date','AND(ISPICKVAL(Status__c,"RetryDue"),ISBLANK(Next_Attempt_At__c))','Retry work requires a next-attempt timestamp.')

for obj in ['Enrollment__c','Match_Request__c','Assignment__c','Goal__c']:
    add(obj,'AO_Positive_Version','Record_Version__c < 1','Record version must be at least one.')
add('Mentor_Application__c','AO_Positive_Version','Submission_Version__c < 1','Submission version must be at least one.')
