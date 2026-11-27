"""Unassigned, internal-only read capabilities; no object-wide record grants."""
PERSONAS = {
    'AO_Programme_Coordinator': {
        'label': 'AO Programme Coordinator',
        'objects': {'Programme__c', 'Enrollment__c', 'Mentor_Application__c',
                    'Public_Mentor__c', 'Match_Request__c', 'Assignment__c', 'Agreement_Version__c'},
    },
    'AO_Programme_Leadership': {
        'label': 'AO Programme Leadership',
        'objects': {'Programme__c', 'Enrollment__c', 'Assignment__c'},
        'fields': {
            'Programme__c': {'Public_Title','Delivery_Model','Status','Start_Date','End_Date','Participant_Limit'},
            'Enrollment__c': {'Programme','Role','Status'},
            'Assignment__c': {'Programme','Status','Started_On','Closed_On'},
        },
    },
    'AO_Governance_Reviewer': {
        'label': 'AO Governance Reviewer',
        'objects': {'Agreement_Version__c','Acceptance__c','Audit_Event__c'},
    },
    'AO_Operations_Monitor': {
        'label': 'AO Operations Monitor', 'objects': {'Delivery_Intent__c'},
    },
}

def can_read(persona, obj, name, definition):
    if obj not in persona['objects']:
        return False
    selected = persona.get('fields', {}).get(obj)
    if selected is not None and name not in selected:
        return False
    # No Contact CRUD is granted while its inherited internal privacy is unresolved.
    # Do not expose relationship IDs into otherwise unavailable object families.
    if definition['type'] in {'Lookup','MasterDetail'}:
        return definition['referenceTo'] in persona['objects']
    return True
