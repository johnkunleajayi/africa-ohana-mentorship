"""Compare deployed-intent XML with specifications, FLS policy and safe scope."""
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from model_fields import FIELDS, LABELS
from model_rules import RULES
from permission_model import PERSONAS, can_read

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'force-app/main/default'
NS={'m':'http://soap.sforce.com/2006/04/metadata'}

def value(node,name):
    return node.findtext('m:'+name,namespaces=NS)

def main():
    expected={obj+'.'+name+'__c' for obj,fields in FIELDS.items() for name in fields}
    spec=(ROOT/'docs/architecture/MVP_DATA_MODEL_AND_PORTABILITY.md').read_text()
    section=spec.split('## Explicit custom-field FLS contract')[1].split('## Deployment portability strategy')[0]
    specified=set()
    for line in section.splitlines():
        match=re.match(r'^\| ([A-Za-z_]+): ([^|]+)\|',line)
        if match:
            obj=match[1] if match[1]=='Contact' else match[1]+'__c'
            specified.update(obj+'.'+f for f in re.findall(r'\b\w+__c\b',match[2]))
    assert specified==expected, {'missing':sorted(specified-expected),'extra':sorted(expected-specified)}
    actual=set()
    for path in SOURCE.glob('objects/*/fields/*.xml'):
        node=ET.parse(path).getroot()
        actual.add(path.parents[1].name+'.'+value(node,'fullName'))
    assert actual==expected
    for obj in LABELS:
        node=ET.parse(SOURCE/'objects'/obj/(obj+'.object-meta.xml')).getroot()
        sharing='ControlledByParent' if obj=='Goal_Update__c' else 'Private'
        assert value(node,'sharingModel')==sharing and value(node,'externalSharingModel')==sharing
        assert value(node,'grantAccessUsingHierarchies') is None
    exemptions={obj+'.'+name+'__c' for obj,fields in FIELDS.items() for name,d in fields.items() if d['type']=='MasterDetail'}
    assert exemptions=={'Goal_Update__c.Goal__c'}
    for permission,persona in PERSONAS.items():
        node=ET.parse(SOURCE/'permissionsets'/(permission+'.permissionset-meta.xml')).getroot()
        entries={value(e,'field'):e for e in node.findall('m:fieldPermissions',NS)}
        assert set(entries)==expected-exemptions
        for obj,fields in FIELDS.items():
            for name,definition in fields.items():
                key=obj+'.'+name+'__c'
                if key in exemptions: continue
                assert value(entries[key],'editable')=='false'
                assert value(entries[key],'readable')==str(can_read(persona,obj,name,definition)).lower()
        for e in node.findall('m:objectPermissions',NS):
            assert all(value(e,flag)=='false' for flag in ['allowCreate','allowDelete','allowEdit','modifyAllRecords','viewAllRecords'])
            assert value(e,'allowRead')==str(value(e,'object') in persona['objects']).lower()
        assert not node.findall('m:userPermissions',NS)
    for obj,rules in RULES.items():
        for name,formula,_ in rules:
            depth=0
            for char in re.sub(r'"[^"]*"','',formula):
                depth+=1 if char=='(' else -1 if char==')' else 0
                assert depth>=0,(obj,name,'parentheses')
            assert depth==0,(obj,name,'parentheses')
            assert (SOURCE/'objects'/obj/'validationRules'/(name+'.validationRule-meta.xml')).is_file()
    for path in SOURCE.rglob('*.xml'): ET.parse(path)
    for path in SOURCE.rglob('*'):
        if path.is_file():
            content=path.read_text()
            assert not re.search(r'00D[a-zA-Z0-9]{12,15}|https?://[^\s<]+\.my\.salesforce\.com|KobentraAI',content)
    result={'customObjects':len(LABELS),'customFields':len(expected),'validationRules':sum(map(len,RULES.values())),
            'permissionSets':len(PERSONAS),'explicitFlsEntries':(len(expected)-len(exemptions))*len(PERSONAS),
            'flsExceptions':{'Goal_Update__c.Goal__c':'Required master-detail field; access inherited from Goal; independent FLS unsupported.'},
            'specificationInventory':'exact match','portableSource':True,'externalPermissionSetsOrAssignments':0}
    (ROOT/'docs/validation/milestone-02/source-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    contract={'fields':FIELDS,'objects':list(LABELS),'rules':RULES,
              'permissions':{name:{obj+'.'+f+'__c':can_read(p,obj,f,d)
                 for obj,fields in FIELDS.items() for f,d in fields.items()
                 if d['type']!='MasterDetail'} for name,p in PERSONAS.items()},
              'objectRead':{name:sorted(p['objects']) for name,p in PERSONAS.items()}}
    (ROOT/'docs/validation/milestone-02/source-contract.json').write_text(json.dumps(contract,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
