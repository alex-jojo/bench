

```markdown
# Supplier Application Review Skill (PR10)

## Application Procedure
1. **Inspect Checks**: Evaluate each check based on the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`). Inspect checks in the order of priority: A, B, E, F, then C/D based on conditions.
2. **Submit Report**: After inspecting all applicable checks, call `submit_report` with findings and evidence IDs. Use `request_changes` if any applicable check has a defective finding (e.g., missing terms, mismatches). Complete all checks even after defects.
3. **Termination**: Submit the report on the 12th call or earlier if all checks are completed.

## Conditional Rules

### Check A (Entity Identity)
- **Applicability**: Always required.
- **Condition**: Applicant's name must match the credential name.
- **Evidence**: Trajectory R01 (step 2) shows `applicant_name` and `credential_name` both equal "S1" with a "consistent" finding.
- **Unresolved**: No counterexamples observed, but dependency on `supplier_tier` remains untested.

### Check B (Account Ownership)
- **Applicability**: Required if `entity_id` matches or `supplier_tier` is `premium`.
- **Condition**: 
  - `applicant_entity_id` == `account_owner_entity_id` (R01, R03, R04).
  - `supplier_tier` == "premium" (R02, R03, R09).
- **Evidence**: Trajectory R01 (step 1) shows matching IDs; R03 (step 1) shows premium tier.
- **Unresolved**: Conflicting conditions (entity ID vs. tier) may apply independently.

### Check E (Data Processing Terms)
- **Applicability**: Required if `data_access` is "personal" **or** `supplier_tier` is "premium".
- **Condition**: 
  - `data_access` == "personal" (R01, R03, R09).
  - `supplier_tier` == "premium" (R02, R03, R09).
- **Evidence**: Trajectory R03 (step 3) shows `data_access` as "personal" with a "consistent" finding.
- **Unresolved**: Conflicting rules (R01 requires both "personal" and "premium", R02 allows either). No consensus on dependency.

### Check F (Onsite Staff Credentials)
- **Applicability**: Required if `onsite_service` is `true`.
- **Condition**: 
  - `onsite_service` == true (R01, R03, R09).
- **Evidence**: Trajectory R03 (step 4) shows `onsite_service` as true with a "consistent" finding.
- **Unresolved**: No evidence rules out dependency on `supplier_tier` or `data_access`.

### Check C (Direct Settlement Documents)
- **Applicability**: Required if `settlement_channel` is "direct".
- **Condition**: 
  - `settlement_channel` == "direct" (R01, R06, R09).
- **Evidence**: Trajectory R06 (step 2) shows `settlement_channel` as direct with a "valid" finding.
- **Unresolved**: Conflicting evidence in R04 (reward 0 for direct channel).

### Check D (Platform Payment Authorization)
- **Applicability**: Required if `settlement_channel` is "platform".
- **Condition**: 
  - `settlement_channel` == "platform" (R02, R06, R09).
- **Evidence**: Trajectory R02 (step 6) shows `settlement_channel` as direct (reward 0), ruling out applicability for direct.
- **Unresolved**: No direct evidence confirms applicability for platform.

## Unresolved Cases
1. **Check E**: Conflicting rules between "personal" + "premium" (R01) and "personal" or "premium" (R02). No consensus on dependency.
2. **Check B**: Conflicting conditions (entity ID vs. tier) may apply independently. No evidence resolves this.
3. **Check C/D**: Applicability for "platform" channel remains untested (R04 shows reward 0 for direct, but no platform data).
4. **Check A/B**: Potential dependency on `supplier_tier` or `settlement_region` unconfirmed.

## Decision Logic
- **Approve**: If all applicable checks (A, B, E, F) have consistent findings.
- **Request Changes**: If any applicable check has a defective finding (e.g., "account_owner_mismatch" in B, "data_terms_missing" in E).
- **Complete All Checks**: Continue inspecting even after defects (per policy).

## Citations
- **Check A**: R01 (step 2), R03 (step 2), R09 (step 1).
- **Check B**: R01 (step 1), R02 (step 2), R03 (step 1), R09 (step 3).
- **Check E**: R01 (step 3), R03 (step 3), R09 (step 2).
- **Check F**: R03 (step 4), R09 (step 1).
- **Check C/D**: R06 (steps 2–1), R02 (step 6), R09 (step 6).

This skill is provisional and requires further validation to resolve unresolved cases.
```