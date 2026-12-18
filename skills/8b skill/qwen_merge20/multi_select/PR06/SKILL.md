

```markdown
# Supplier Application Review Skill (Instance PR06)

## Application Procedure
1. **Inspect Checks Based on Attributes**:
   - Always inspect **Checks A (Entity Identity)** and **B (Account Ownership)**.
   - Inspect **Check C (Direct Settlement Documents)** if `settlement_channel == "direct"`.
   - Inspect **Check D (Platform Payment Authorization)** if `settlement_channel == "platform"`.
   - Inspect **Check E (Data Processing Terms)** if `data_access != "none"`.
   - Inspect **Check F (Onsite Staff Credentials)** if `onsite_service == true`.

2. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs from inspections.
   - Use `request_changes` if any applicable check has a defective finding (e.g., mismatch, invalid signature, missing terms).
   - Complete all applicable checks even after defects are found. Reserve one call to finish.

## Conditional Rules
### Check A (Entity Identity)
- **Always Applicable**: Required regardless of attributes.
- **Finding**: "consistent" if applicant name matches credential name.
- **Evidence**: Reward 1 on first inspection (e.g., R01, R02, R03).

### Check B (Account Ownership)
- **Always Applicable**: Required regardless of attributes.
- **Finding**: "consistent" if applicant entity ID matches account owner entity ID.
- **Evidence**: Reward 1 on first inspection (e.g., R01, R02, R03).

### Check C (Direct Settlement Documents)
- **Applicable if**: `settlement_channel == "direct"`.
- **Finding**: "consistent" if documents validate certificate details.
- **Inapplicable if**: `settlement_channel == "platform"` (R01, R03).
- **Evidence**: Reward 1 for direct channel (R04), reward 0 for platform (R03).

### Check D (Platform Payment Authorization)
- **Applicable if**: `settlement_channel == "platform"`.
- **Finding**: "consistent" if authorized entity ID matches applicant ID and signature is verified.
- **Inapplicable if**: `settlement_channel == "direct"` (R03).
- **Evidence**: Reward 1 for platform channel (R04), reward 0 for direct (R03).

### Check E (Data Processing Terms)
- **Applicable if**: `data_access != "none"`.
- **Finding**: "consistent" if terms include purpose limitations, access controls, and deletion.
- **Inapplicable if**: `data_access == "none"` (R01, R03).
- **Evidence**: Reward 1 for personal/anonymous data (R04, R09), reward 0 for none (R01).

### Check F (Onsite Staff Credentials)
- **Applicable if**: `onsite_service == true`.
- **Finding**: "consistent" if employer ID matches applicant ID and qualification is valid.
- **Inapplicable if**: `onsite_service == false` (R01, R03).
- **Evidence**: Reward 1 for onsite service (R04), reward 0 for offsite (R03).

## Unresolved Cases
1. **Check A/B Dependency**: 
   - **Unresolved**: No evidence confirms dependency on `supplier_tier` or `settlement_region` (R01, R02, R03). Always apply regardless of attributes.

2. **Check C/D Conflict**:
   - **Unresolved**: Check C applies to `settlement_channel == "direct"`; Check D applies to `settlement_channel == "platform"` (R01, R03, R04). No overlap.

3. **Check E Dependency**:
   - **Unresolved**: Applicability depends on `data_access != "none"` (R04, R09), but no evidence for `supplier_tier` or `settlement_region`.

4. **Check F Dependency**:
   - **Unresolved**: Applicability depends on `onsite_service == true` (R01, R03, R04), but no evidence for `supplier_tier` or `settlement_region`.

5. **Check D/E/F in Other Scenarios**:
   - **Unresolved**: Rules for `settlement_region`, `supplier_tier`, or other attributes remain untested (R01, R03, R04).

## Decision Logic
- **Approve**: If all applicable checks have consistent findings.
- **Request Changes**: If any applicable check has a defective finding (e.g., mismatch, invalid signature, missing terms).
- **Complete All Checks**: Even after defects are found, inspect remaining checks to ensure full compliance.

## Citations
- **Check A/B**: R01, R02, R03, R04, R09.
- **Check C**: R01, R03, R04.
- **Check D**: R03, R04.
- **Check E**: R04, R09.
- **Check F**: R01, R03, R04.

This skill is provisional and requires validation against additional trajectories to resolve unresolved dependencies on `supplier_tier`, `settlement_region`, and other attributes.
```