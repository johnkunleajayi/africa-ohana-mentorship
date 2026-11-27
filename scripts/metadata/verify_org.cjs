// Read-only verification using the user's existing Salesforce CLI SDK.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { createRequire } = require('node:module');

async function main() {
    const args = process.argv.slice(2);
    const option = name => {
        const index = args.indexOf(name);
        assert(index >= 0 && args[index + 1], `Missing ${name}`);
        return args[index + 1];
    };
    const alias = option('--target-org');
    const expectedId = option('--expected-org-id');
    const cliRoot = option('--cli-root');
    const sdkRequire = createRequire(path.join(cliRoot, 'package.json'));
    const { Org } = sdkRequire('@salesforce/core');
    const org = await Org.create({ aliasOrUsername: alias });
    assert.equal(org.getOrgId(), expectedId, 'Org identity mismatch; no inspection performed');
    const connection = org.getConnection('68.0');
    const root = path.resolve(__dirname, '../..');
    const evidence = path.join(root, 'docs/validation/milestone-02');
    const contract = JSON.parse(fs.readFileSync(path.join(evidence, 'source-contract.json'), 'utf8'));
    const list = value => Array.isArray(value) ? value : value ? [value] : [];
    const truth = value => value === true || value === 'true';
    const normalize = value => String(value).replace(/\s/g, '');
    const objectResults = [];
    let fieldsChecked = 0, rulesChecked = 0, relationshipsChecked = 0;
    const names = Object.keys(contract.fields);
    for (let offset = 0; offset < names.length; offset += 10) {
        const objects = list(await connection.metadata.read('CustomObject', names.slice(offset, offset + 10)));
        for (const object of objects) {
            const obj = object.fullName;
            assert(contract.fields[obj], `Unexpected metadata object ${obj}`);
            if (obj !== 'Contact') {
                const sharing = obj === 'Goal_Update__c' ? 'ControlledByParent' : 'Private';
                assert.equal(object.sharingModel, sharing, `${obj} internal OWD`);
                assert.equal(object.externalSharingModel, sharing, `${obj} external OWD`);
            }
            const fields = new Map(list(object.fields).map(f => [f.fullName, f]));
            for (const [name, expected] of Object.entries(contract.fields[obj])) {
                const actual = fields.get(name + '__c');
                assert(actual, `Missing ${obj}.${name}__c`);
                assert.equal(actual.type, expected.type, `${obj}.${name} field type`);
                if (expected.unique) assert(truth(actual.unique), `${obj}.${name} unique`);
                if (expected.referenceTo) {
                    assert.equal(actual.referenceTo, expected.referenceTo, `${obj}.${name} target`);
                    assert.equal(actual.relationshipName, expected.relationshipName, `${obj}.${name} relationship`);
                    if (expected.type === 'Lookup') assert.equal(actual.deleteConstraint,
                        expected.referenceTo === 'User' ? 'SetNull' : 'Restrict');
                    if (expected.type === 'MasterDetail') assert(!truth(actual.reparentableMasterDetail));
                    relationshipsChecked++;
                }
                if (expected.values) {
                    assert(truth(actual.valueSet.restricted), `${obj}.${name} restricted picklist`);
                    assert.deepEqual(list(actual.valueSet.valueSetDefinition.value).map(v => v.fullName), expected.values);
                }
                fieldsChecked++;
            }
            const rules = new Map(list(object.validationRules).map(r => [r.fullName, r]));
            for (const [name, formula] of contract.rules[obj] || []) {
                assert(rules.has(name), `Missing ${obj}.${name}`);
                assert(truth(rules.get(name).active), `${obj}.${name} inactive`);
                assert.equal(normalize(rules.get(name).errorConditionFormula), normalize(formula), `${obj}.${name} formula`);
                rulesChecked++;
            }
            objectResults.push({ object: obj, fieldsVerified: Object.keys(contract.fields[obj]).length,
                internalSharing: object.sharingModel, externalSharing: object.externalSharingModel });
        }
    }
    assert.equal(objectResults.length, names.length);
    const permissions = list(await connection.metadata.read('PermissionSet', Object.keys(contract.permissions)));
    const permissionResults = [];
    for (const permission of permissions) {
        const name = permission.fullName;
        assert(contract.permissions[name]);
        const fields = new Map(list(permission.fieldPermissions).map(f => [f.field, f]));
        for (const [field, expectedRead] of Object.entries(contract.permissions[name])) {
            const actual = fields.get(field);
            assert.equal(truth(actual?.readable), expectedRead, `${name}:${field} read`);
            assert(!truth(actual?.editable), `${name}:${field} edit`);
        }
        const reads = [];
        for (const object of list(permission.objectPermissions)) {
            assert(!truth(object.allowCreate) && !truth(object.allowEdit) && !truth(object.allowDelete));
            assert(!truth(object.viewAllRecords) && !truth(object.modifyAllRecords));
            if (truth(object.allowRead)) reads.push(object.object);
        }
        assert.deepEqual(reads.sort(), contract.objectRead[name]);
        assert(!list(permission.userPermissions).some(p => truth(p.enabled)), 'Unexpected system grant');
        permissionResults.push({ name, verifiedFlsDecisions: Object.keys(contract.permissions[name]).length,
            readableObjects: reads, writesOrBroadGrants: false });
    }
    assert.equal(permissionResults.length, 4);
    const permissionNames = Object.keys(contract.permissions).map(n => `'${n}'`).join(',');
    const assignments = await connection.query(`SELECT COUNT() FROM PermissionSetAssignment WHERE PermissionSet.Name IN (${permissionNames})`);
    assert.equal(assignments.totalSize, 0, 'Permission sets must remain unassigned');
    const communities = await connection.metadata.read('CommunitiesSettings', 'Communities');
    assert(!truth(communities.enableNetworksEnabled), 'Digital Experiences must remain disabled');
    const result = { success: true, targetAlias: alias, orgId: expectedId, apiVersion: '68.0',
        customObjectsVerified: contract.objects.length, fieldsVerified: fieldsChecked,
        validationRulesVerified: rulesChecked, relationshipsVerified: relationshipsChecked,
        objects: objectResults, permissions: permissionResults, permissionSetAssignments: 0,
        digitalExperiencesEnabled: false,
        limitations: ['Role-hierarchy override is not exposed by CustomObject metadata and was not configured.',
            'Required master-detail FLS is inherited; explicit FLS is unsupported for that one field.',
            'Salesforce omits false FLS rows; absent rows were verified as no grant, not as an explicit deny.',
            'No external licences, users, relationship shares or workflows were activated.'] };
    fs.writeFileSync(path.join(evidence, 'deployed-verification.json'), JSON.stringify(result, null, 2) + '\n');
    console.log(JSON.stringify({ success: true, fieldsChecked, rulesChecked, relationshipsChecked,
        permissionSetsChecked: permissionResults.length, permissionSetAssignments: 0 }));
}
main().catch(error => {
    console.error(JSON.stringify({ success: false, error: error.message }));
    process.exitCode = 1;
});
