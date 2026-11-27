"""Render small Salesforce DX XML files from the explicit MVP model."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from model_fields import FIELDS, LABELS
from model_rules import RULES
from permission_model import PERSONAS, can_read

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'force-app/main/default'
NS = 'http://soap.sforce.com/2006/04/metadata'
ET.register_namespace('', NS)

def tag(parent, name, value):
    if value is not None:
        ET.SubElement(parent, name).text = str(value).lower() if isinstance(value, bool) else str(value)

def xml(kind):
    return ET.Element(kind, xmlns=NS)

def save(path, element):
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.indent(element, space='    ')
    ET.ElementTree(element).write(path, encoding='UTF-8', xml_declaration=True)
    with path.open('a', encoding='utf-8') as stream:
        stream.write('\n')

def label(name):
    return name.replace('_', ' ')

def render_object(obj):
    singular, plural, prefix = LABELS[obj]
    detail = obj == 'Goal_Update__c'
    node = xml('CustomObject')
    for key, value in {
        'deploymentStatus': 'Deployed',
        'description': 'Africa Ohana MVP schema. Internal ownership; no external access is configured.',
        'enableActivities': False, 'enableBulkApi': True, 'enableFeeds': False,
        'enableHistory': False, 'enableReports': obj not in {'Audit_Event__c','Delivery_Intent__c'},
        'enableSearch': False, 'enableStreamingApi': True,
        'externalSharingModel': 'ControlledByParent' if detail else 'Private',
    }.items():
        tag(node, key, value)
    tag(node, 'label', singular)
    name = ET.SubElement(node, 'nameField')
    tag(name,'displayFormat', prefix+'-{000000}')
    tag(name,'label',singular+' Number')
    tag(name,'type','AutoNumber')
    tag(node,'pluralLabel',plural)
    tag(node,'sharingModel','ControlledByParent' if detail else 'Private')
    save(SOURCE/'objects'/obj/(obj+'.object-meta.xml'), node)

def render_field(obj, name, definition):
    node = xml('CustomField')
    tag(node,'fullName',name+'__c')
    kind = definition['type']
    attrs = {'description': 'MVP specification field; access explicitly classified in internal permission sets.',
             'label': label(name), 'type': kind}
    if kind == 'Text':
        attrs.update(length=definition['length'], required=False, unique=definition['unique'])
        if definition['unique']:
            attrs['caseSensitive'] = True
    elif kind == 'LongTextArea':
        attrs.update(length=definition['length'],visibleLines=definition['visibleLines'])
    elif kind == 'Number':
        attrs.update(precision=definition['precision'],scale=definition['scale'],required=False,
                     defaultValue=definition.get('defaultValue'))
    elif kind == 'Checkbox':
        attrs['defaultValue'] = definition['defaultValue']
    elif kind in {'Lookup','MasterDetail'}:
        attrs.update(referenceTo=definition['referenceTo'],
                     relationshipLabel='AO '+label(name)+' Records',
                     relationshipName=definition['relationshipName'])
        if kind == 'Lookup':
            attrs.update(deleteConstraint='SetNull' if definition['referenceTo']=='User' else 'Restrict',required=False)
        else:
            attrs.update(relationshipOrder=0,reparentableMasterDetail=False,writeRequiresMasterRead=True)
    elif kind in {'Picklist','Date','DateTime'}:
        attrs['required'] = False
    for key in sorted(attrs):
        tag(node,key,attrs[key])
    if kind == 'Picklist':
        vs = ET.SubElement(node,'valueSet')
        tag(vs,'restricted',True)
        values = ET.SubElement(vs,'valueSetDefinition')
        tag(values,'sorted',False)
        for value in definition['values']:
            item = ET.SubElement(values,'value')
            tag(item,'fullName',value)
            tag(item,'default',value == definition['default'])
            tag(item,'label',re.sub(r'(?<=[a-z])(?=[A-Z])',' ',value))
    save(SOURCE/'objects'/obj/'fields'/(name+'__c.field-meta.xml'),node)

def render_rules(obj):
    for name, formula, message in RULES.get(obj, []):
        node=xml('ValidationRule')
        for key,value in [('fullName',name),('active',True),('errorConditionFormula',formula),('errorMessage',message)]:
            tag(node,key,value)
        save(SOURCE/'objects'/obj/'validationRules'/(name+'.validationRule-meta.xml'),node)

def render_permissions(name, persona):
    node=xml('PermissionSet')
    tag(node,'description','Internal unassigned read capability only. No lifecycle writes, Contact CRUD, record-wide or external grants.')
    for obj, fields in FIELDS.items():
        for field_name, definition in fields.items():
            if definition['type']=='MasterDetail':
                continue  # Salesforce does not support independent FLS on required MD fields.
            entry=ET.SubElement(node,'fieldPermissions')
            tag(entry,'editable',False)
            tag(entry,'field',obj+'.'+field_name+'__c')
            tag(entry,'readable',can_read(persona,obj,field_name,definition))
    tag(node,'hasActivationRequired',False)
    tag(node,'label',persona['label'])
    for obj in FIELDS:
        entry=ET.SubElement(node,'objectPermissions')
        for key,value in [('allowCreate',False),('allowDelete',False),('allowEdit',False),
                          ('allowRead',obj in persona['objects']),('modifyAllRecords',False),
                          ('object',obj),('viewAllRecords',False)]:
            tag(entry,key,value)
    save(SOURCE/'permissionsets'/(name+'.permissionset-meta.xml'),node)

def render_manifest():
    node=xml('Package')
    types={
        'CustomObject': list(LABELS),
        'CustomField':['Contact.'+name+'__c' for name in FIELDS['Contact']],
        'ValidationRule':['Contact.'+rule[0] for rule in RULES['Contact']],
        'PermissionSet':list(PERSONAS),
        'ApexClass':['AO_MvpSchemaTest'], 'ApexTrigger':['AO_AgreementVersionGuard'],
    }
    for kind,members in types.items():
        entry=ET.SubElement(node,'types')
        for member in members:
            tag(entry,'members',member)
        tag(entry,'name',kind)
    tag(node,'version','68.0')
    save(ROOT/'manifest/milestone-02.xml',node)

if __name__ == '__main__':
    for obj, fields in FIELDS.items():
        if obj in LABELS:
            render_object(obj)
        for name,definition in fields.items():
            render_field(obj,name,definition)
        render_rules(obj)
    for name,persona in PERSONAS.items():
        render_permissions(name,persona)
    render_manifest()
    print(f'Rendered {len(LABELS)} objects, {sum(map(len,FIELDS.values()))} fields, '
          f'{sum(map(len,RULES.values()))} rules and {len(PERSONAS)} internal permission sets.')
