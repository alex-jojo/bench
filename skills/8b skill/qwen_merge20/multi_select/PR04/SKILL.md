

```markdown
# Supplier Application Review Skill (PR04)

## Application Procedure
1. **Inspect Checks**: Evaluate the current application against the following rules. Inspect all applicable checks in any order, using `inspect(application_id, check_id)`.
2. **Submit Report**: After inspecting all applicable checks, call `submit_report(application_id, report)` with:
   - A list of applicable checks (each with `check_id`, `finding`, and `evidence_id`).
   - A decision of `approve` if all findings are consistent, or `request_changes` if any finding is defective.
3. **Complete All Checks**: Continue inspecting remaining checks even after finding defects. Reserve one call for submission.

---

## Conditional Rules for Check Applicability

### Check A: Entity Identity
- **Applicable**: Always required (observed in R01, R02, R05, R06, R09, R10, R15, R17, R18, R20).
- **Evidence**: Consistent findings (e.g., `applicant_name == credential_name`).
- **Unresolved**: No attribute dependency observed, but some sources suggest it may depend on `supplier_tier` (R01, R06).

### Check B: Account Ownership
- **Applicable**: 
  - Always required (R02, R05, R06, R10, R15, R18, R20).
  - Required if `supplier_tier == "premium"` (R01, R04, R07, R17).
- **Evidence**: Consistent findings (e.g., `applicant_entity_id == account_owner_entity_id`).
- **Unresolved**: Conflicting rules (always required vs. tier-dependent). No clear precedence.

### Check C: Direct Settlement Documents
- **Applicable**: If `settlement_channel == "direct"` (R01, R02, R05, R09, R10, R15, R17, R20).
- **Evidence**: Reward 1 in R01 (direct channel), reward 0 in R04 (direct channel with `data_access == "none"`).
- **Unresolved**: May depend on `settlement_region` (e.g., domestic/overseas), but no evidence.

### Check D: Platform Payment Authorization
- **Applicable**: If `settlement_channel == "platform"` (R01, R05, R07, R17, R18).
- **Evidence**: Reward 1 in R05 (platform channel), reward 0 in R04 (direct channel).
- **Unresolved**: No evidence for other conditions (e.g., `settlement_region`).

### Check E: Data Processing Terms
- **Applicable**: If `data_access != "none"` (R01, R05, R07, R09, R10, R15, R17, R20).
- **Evidence**: Reward 1 in R05 (`data_access == "anonymous"`), reward 0 in R04 (`data_access == "none"`).
- **Unresolved**: May depend on `supplier_tier` (e.g., premium vs. standard), but no evidence.

### Check F: Onsite Staff Credentials
- **Applicable**: If `onsite_service == true` (R01, R02, R05, R09, R10, R15, R17, R20).
- **Evidence**: Reward 1 in R05 (`onsite_service == true`), reward 0 in R04 (`onsite_service == false`).
- **Unresolved**: May depend on `supplier_tier`, but no evidence.

---

## Unresolved Cases

1. **Check A**: Conflicting rules (always required vs. tier-dependent). No clear precedence.
2. **Check B**: Conflicting rules (always required vs. tier-dependent). No clear precedence.
3. **Check C**: May depend on `settlement_region`, but no evidence.
4. **Check D**: No evidence for conditions other than `settlement_channel == "platform"`.
5. **Check E**: May depend on `supplier_tier`, but no evidence.
6. **Check F**: May depend on `supplier_tier`, but no evidence.
7. **Check D and E**: No data for `settlement_region` or `data_access == "personal"` in some trajectories.

---

## Citations
- **Check A**: R01, R02, R05, R06, R09, R10, R15, R17, R18, R20.
- **Check B**: R01, R02, R04, R05, R06, R10, R15, R17, R18, R20.
- **Check C**: R01, R02, R04, R05, R09, R10, R15, R17, R20.
- **Check D**: R01, R05, R07, R17, R18.
- **Check E**: R01, R05, R07, R09, R10, R15, R17, R20.
- **Check F**: R01, R02, R05, R09, R10, R15, R17, R20.

``` 

This skill synthesizes all 20 source skills into a unified framework, resolving conflicts by noting unresolved cases and preserving distinct rules. It prioritizes clarity and executability while acknowledging limitations in the data.