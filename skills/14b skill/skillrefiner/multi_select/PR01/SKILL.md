---
name: pr01-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A: Entity identity
- **Condition**: Unresolved. No consistent attribute linkage observed across episodes (e.g., R01, R04, R14, R17, R19). Reward=1 in cases where applicant_name == credential_name (e.g., R05, R14), but no definitive rule derived.
- **Action**: Inspect if applicant_name matches credential_name. No attribute dependency confirmed.

### Check B: Account ownership
- **Condition**: Applies when **account_owner_entity_id == applicant_entity_id** OR **supplier_tier == 'premium'** (supported by R03, R11, R16, R17). Contradictory cases exist (e.g., R03: data_access='none', supplier_tier='standard' with reward=1), but cluster evidence prioritizes entity ID match or premium tier.
- **Action**: Inspect if entity IDs match or supplier_tier is premium.

### Check C: Direct settlement documents
- **Condition**: **settlement_channel == 'direct'** (confirmed in R01, R03, R06, R08, R12, R18). Reward=0 when settlement_channel='platform' (R02, R09, R11).
- **Action**: Inspect only when settlement_channel is direct.

### Check D: Platform payment authorization
- **Condition**: **settlement_channel == 'platform'** (confirmed in R02, R09, R15, R16, R18). Reward=0 when settlement_channel='direct' (R01, R10, R14).
- **Action**: Inspect only when settlement_channel is platform.

### Check E: Data processing terms
- **Condition**: **data_access == 'personal'** (confirmed in R01, R05, R11, R12, R18). Reward=0 when data_access='none' or 'anonymous' (R02, R04, R10, R13, R16).
- **Action**: Inspect only when data_access is personal.

### Check F: Onsite staff credentials
- **Condition**: **onsite_service == true** (confirmed in R01, R08, R12, R13, R14, R17, R20). Reward=0 when onsite_service=false (R07, R16).
- **Action**: Inspect only when onsite_service is true.

## Procedure
1. Use the current application ID.
2. For each check, apply the derived conditions to determine applicability.
3. Use `inspect()` for applicable checks, then compile findings into `submit_report()` with decision logic:
   - **Approve** if all applicable checks have non-defective findings.
   - **Request changes** if any applicable check has a defective finding.
4. Ensure no duplicate checks in the report; include only those explicitly applicable based on conditions.
5. Terminate with `submit_report()` within 12 calls.
