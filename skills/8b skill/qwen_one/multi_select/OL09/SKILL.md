

**Skill: Onboarding Section Selection Based on Employee Attributes**

**Supported Rules:**
1. **Always include**:
   - `a` (Appointment) - Mandatory for all cases.
   - `y` (Anniversary benefit) - Always added, possibly as a default.

2. **Conditional Inclusions**:
   - **`b` (Onboarding contact)**: Add if `cross_city_move` is true (employee relocates).
   - **`x` (Referral award)**: Add if `cross_city_move` is true **or** `support_requested` is true (relocation support needed).
   - **`d` (Equipment handover)**: Add if `company_equipment` is true (company provides equipment).
   - **`c` (Training schedule)**: Add if `cohort_training` is true (employee attends training).
   - **`e` (Relocation support)**: Add if `support_requested` is true (employee explicitly requests support).
   - **`f` (Remote access)**: Add if `normally_remote` is false (employee works on-site).

**Unresolved Alternatives**:
- **`e` (Relocation support)**: In R02, `support_requested` was false, yet `e` was added. This contradicts the rule, suggesting potential exceptions (e.g., implicit support for cross-city moves). Further policy clarification is needed.
- **`d` (Equipment handover)**: In R01, `company_equipment` was false, but `d` was added, leading to a failed task. This indicates possible policy ambiguity or misinterpretation of `d`'s applicability.

**Evidence**:
- **R02**: `cross_city_move` false, `support_requested` false → `e` added (conflict).
- **R01**: `company_equipment` false, `d` added (incorrect, task failed).
- **R10**: `company_equipment` true, `d` not added (conflict).

**Conclusion**:
The skill prioritizes `a` and `y` as mandatory. Conditional rules align with observed patterns, but exceptions (e.g., `e` and `d`) require further validation. Always verify against the policy and resolve ambiguities in edge cases.