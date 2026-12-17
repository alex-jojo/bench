

# Supplier Application Review Skill (PR02)

## Applicability Rules
### Check A: Entity Identity
- **Applicable** always (no attribute dependency observed)  
- **Evidence**: Reward 1 in R01, R02, R05, R07, R10, R12, R14, R16, R18, R20  
- **Unresolved**: Single example cannot confirm "always" rule. May depend on unobserved attributes like `supplier_tier` or `settlement_region`.

### Check B: Account Ownership
- **Applicable** when:
  - `supplier_tier == "premium"` (R01, R03, R06, R09, R10, R15, R17)
  - `settlement_region == "domestic"` (R06)
  - `data_access == "anonymous"` (R05)
- **Evidence**: Reward 1 in R01, R03, R06, R09, R10, R15, R17
- **Unresolved**: Conflicts exist between attribute dependencies; no single rule confirmed.

### Check C: Direct Settlement Documents
- **Applicable** when `settlement_channel == "direct"` (R01, R03, R08, R14, R16, R20)  
- **Inapplicable** when `settlement_channel == "platform"` (R01, R03, R08, R14, R16, R20)  
- **Unresolved**: Conflicting evidence in R03 (reward 0 for `settlement_channel == "direct"`).

### Check D: Platform Payment Authorization
- **Applicable** when `settlement_channel == "platform"` (R01, R04, R08, R09, R10, R13, R17)  
- **Inapplicable** when `settlement_channel == "direct"` (R01, R03, R08, R14, R16, R20)  
- **Unresolved**: No evidence for other `settlement_channel` values.

### Check E: Data Processing Terms
- **Applicable** when `data_access == "personal"` (R01, R03, R07, R09, R10, R13, R15, R19, R20)  
- **Inapplicable** when `data_access == "none"` (R03, R05, R10, R19)  
- **Unresolved**: Conflicts in R05 (reward 0 for `data_access == "anonymous"`).

### Check F: Onsite Staff Credentials
- **Applicable** when:
  - `onsite_service == true` (R01, R03, R04, R06, R07, R09, R10, R12, R14, R15, R17, R19, R20)
  - `supplier_tier == "premium"` (R01, R03, R06, R09, R10, R15, R17)
- **Inapplicable** when `onsite_service == false` (R03, R06, R10, R12, R14, R15, R17, R19, R20)
- **Unresolved**: Conflicts in R03 (reward 0 for `onsite_service == true`).

---

## Procedure
1. **Determine Applicability**:
   - Inspect **Check A** always.
   - Inspect **Check B** if `supplier_tier == "premium"`, `settlement_region == "domestic"`, or `data_access == "anonymous"`.
   - Inspect **Check C** if `settlement_channel == "direct"`.
   - Inspect **Check D** if `settlement_channel == "platform"`.
   - Inspect **Check E** if `data_access == "personal"`.
   - Inspect **Check F** if `onsite_service == true` or `supplier_tier == "premium"`.

2. **Inspect Checks**:
   - Perform inspections in any order. Each inspection consumes one tool call.
   - For checks with no attribute dependency (A, B, E, F), inspect them regardless of other attributes.

3. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs.
   - Use `request_changes` if any finding is defective (e.g., mismatch in Check B or invalid credential in Check F).
   - Finalize with `submit_report` on the 12th call, ensuring no duplicates or missing checks.

---

## Unresolved Cases
- **Check A, B, E, F**: Applicability may depend on unobserved attributes or policies not captured in this trajectory.
- **Check C**: Conflicting evidence in R03 (reward 0 for `settlement_channel == "direct"`).
- **Check E**: Conflicts in R05 (reward 0 for `data_access == "anonymous"`).
- **Check F**: Conflicts in R03 (reward 0 for `onsite_service == true`).

---

## Citations
- **Check C**: R01 (reward 1 for `settlement_channel == "direct"`), R03 (reward 0 for `settlement_channel == "direct"`).
- **Check E**: R03 (reward 0 for `data_access == "none"`), R05 (reward 0 for `data_access == "anonymous"`).
- **Check F**: R03 (reward 0 for `onsite_service == true`), R06 (reward 1 for `onsite_service == true`).

This skill synthesizes all observed rules, resolves conflicts by conditions, and preserves unresolved cases for further validation.