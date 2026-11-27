// Published agreement text cannot be protected by FLS or formula rules alone.
trigger AO_AgreementVersionGuard on Agreement_Version__c
    (before insert, before update, before delete) {
    if (Trigger.isDelete) {
        for (Agreement_Version__c prior : Trigger.old) {
            if (prior.Status__c != 'Draft') {
                prior.addError('Published agreement evidence cannot be deleted.');
            }
        }
    } else {
        for (Agreement_Version__c current : Trigger.new) {
            if (current.Status__c != 'Draft') {
                if (String.isBlank(current.Body__c)) {
                    current.addError('Published agreement text is required.');
                } else {
                    String digest = EncodingUtil.convertToHex(
                        Crypto.generateDigest('SHA-256', Blob.valueOf(current.Body__c))
                    );
                    if (!digest.equals(current.Content_Hash__c)) {
                        current.addError('Agreement hash must match the SHA-256 of its exact text.');
                    }
                }
            }
            if (Trigger.isUpdate) {
                Agreement_Version__c prior = Trigger.oldMap.get(current.Id);
                if (prior.Status__c != 'Draft') {
                    Boolean changed = !String.valueOf(current.Body__c).equals(String.valueOf(prior.Body__c)) ||
                        !String.valueOf(current.Content_Hash__c).equals(String.valueOf(prior.Content_Hash__c)) ||
                        !String.valueOf(current.Purpose__c).equals(String.valueOf(prior.Purpose__c)) ||
                        !String.valueOf(current.Version__c).equals(String.valueOf(prior.Version__c)) ||
                        current.Effective_From__c != prior.Effective_From__c;
                    Boolean invalidStatus = current.Status__c != prior.Status__c &&
                        !(prior.Status__c == 'Published' && current.Status__c == 'Retired');
                    if (changed || invalidStatus) {
                        current.addError('Published agreement content is immutable; publish a new version.');
                    }
                }
            }
        }
    }
}
