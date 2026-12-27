

```markdown
# Supplier Application Review Skill: Check Applicability Rules

## Application Procedure
1. **Inspect all applicable checks** in any order, using the `inspect` tool.
2. **Submit a report** with only applicable checks, their findings, and evidence IDs.
3. **Use `approve`** if all applicable checks are consistent; **use `request_changes`** if any finding is defective.
4. **Complete all applicable checks** even after defects are found.

## Conditional Rules

### Check A: Entity Identity
- **Always required**.  
- **Applicable** when the applicant's name matches the credential.  
- **Evidence**: Consistent match in trajectory R01, R02, R03, R14, R15, R18, R20.  
- **Unresolved**: No attribute-based dependency is explicitly tied to this check, but it is always required per policy.

### Check B: Account Ownership
- **Always required**.  
- **Applicable** when the account owner's entity ID matches the applicant's.  
- **Evidence**: Consistent match in trajectory R01, R02, R03, R14, R15, R18, R20.  
- **Unresolved**: No attribute-based dependency is explicitly tied to this check, but it is always required per policy.

### Check C: Direct Settlement Documents
- **Applicable** when `settlement_channel = "direct"` **and** `settlement_region = "domestic"`.  
- **Evidence**: Not applicable in this case (settlement_region = "overseas", R01, R02, R09, R12, R19).  
- **Unresolved**: Applicability depends on `settlement_channel` and `settlement_region`, but no evidence confirms this in all cases.

### Check D: Platform Payment Authorization
- **Applicable** when `settlement_channel = "platform"` **and** `settlement_region = "overseas"`.  
- **Evidence**: Not applicable in this case (settlement_channel = "direct", R01, R02, R09, R12, R19).  
- **Unresolved**: Applicability depends on `settlement_channel` and `settlement_region`, but no evidence confirms this in all cases.

### Check E: Data Processing Terms
- **Applicable** when `data_access = "personal"`.  
- **Evidence**: Applicable in this case (data_access = "personal", R01, R02, R05, R07, R10, R14, R18, R20).  
- **Unresolved**: Not applicable when `data_access = "none"` (R07, R12, R19).

### Check F: Onsite Staff Credentials
- **Applicable** when `onsite_service = "true"`.  
- **Evidence**: Applicable in this case (onsite_service = "true", R01, R02, R03, R05, R07, R10, R14, R18, R20).  
- **Unresolved**: Not applicable when `onsite_service = "false"` (R01, R02, R09, R12, R19).

## Unresolved Cases
- **Check A/B**: No attribute-based dependency is explicitly tied to these checks, but they are always required per policy.
- **Check C/D**: Applicability depends on `settlement_channel` and `settlement_region`, but no evidence confirms this in all cases.
- **Check E**: Not applicable when `data_access = "none"` (R07, R12, R19).
- **Check F**: Not applicable when `onsite_service = "false"` (R01, R02, R09, R12, R19).

## Example Report
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```

## Notes
- **Policy Constraints**: Each check depends on at most two attributes, as per the fixed review policy.
- **Uninspected Checks**: Checks C, D, and others may require further evidence to determine applicability.
- **Defective Material**: Inspecting defective material can earn 1, but this is evidence against the observed case only.
```