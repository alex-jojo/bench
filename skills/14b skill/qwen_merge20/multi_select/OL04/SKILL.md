

# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Always Include** sections `a` (position/start date) and `b` (contact info) regardless of flags.
2. **Check Flags** for conditional sections:
   - Include **section `c`** (training details) if `cohort_training` is **true**.
   - Include **section `d`** (equipment handover) if `company_equipment` is **true**.
   - Include **section `e`** (relocation support) if `support_requested` is **true** (regardless of `cross_city_move`).
   - Include **section `f`** (access slot) if `normally_remote` is **true**.
3. **Copy Fields Exactly** from the reference data for each section (e.g., `access_slot` must match the reference date).
4. **Avoid Duplicates**: Each section must be written only once. Duplicate sections invalidate the letter.
5. **Submit** only when all required sections are included with correct fields and no duplicates.

---

## Conditional Rules

### Always Required Sections
- **Section `a`**: Always included (position, start_date).
- **Section `b`**: Always included (contact_name, contact_email).

### Flag-Dependent Sections
- **Section `c`**: Required when `cohort_training` is **true** (training_session, training_date).
- **Section `d`**: Required when `company_equipment` is **true** (handover_method, handover_date).
- **Section `e`**: Required when `support_requested` is **true** (relocation_contact, relocation_deadline).  
  - **Note**: `cross_city_move` does not affect inclusion of this section (confirmed in R04).
- **Section `f`**: Required when `normally_remote` is **true** (access_slot).

---

## Unresolved Cases
1. **Multi-Attribute Dependencies**:  
   - The policy allows sections to depend on **at most two attributes**, but no confirmed examples exist (e.g., `cross_city_move` + `support_requested` for section `e`).
   - `company_equipment` may require additional sections not tested in this case (e.g., equipment issuance details).

2. **Section `x` (Referral Code)**:  
   - Not required in this case (`referral_code` absent in reference data), but may be required if a "referral" flag is present (untested).

3. **Section `g` (Equipment)**:  
   - In R11, `company_equipment: true` but no equipment section was included, leading to failure. This suggests a potential requirement, but the policy is unclear.

4. **Field Accuracy vs. Flag Logic**:  
   - Sections are **included based on flag values**, but **fields must be copied directly** from the reference (e.g., `access_slot` in R04 failed due to date mismatch, not logic).

---

## Constraints
- **Duplicates**: Any repeated section (e.g., writing section `a` twice) invalidates the letter.
- **Field Mismatches**: Even if all required sections are present, a single incorrect field value (e.g., `access_slot` date) results in failure.
- **Policy Limitations**: This skill is based on the observed flags and reference data. Unconfirmed dependencies (e.g., `cross_city_move` + `support_requested`) or unused sections (e.g., `g`) require further testing.

---

## Example Workflow
1. Work order flags:  
   - `support_requested: true`, `normally_remote: true`, `company_equipment: true`, `cohort_training: false`, `cross_city_move: false`.
2. Write sections:  
   - `a` (always), `b` (always), `d` (company_equipment: true), `e` (support_requested: true), `f` (normally_remote: true).  
   - Skip `c` (cohort_training: false).
3. Verify all fields match the reference data (e.g., `access_slot` date, `handover_date`).
4. Submit the draft with no duplicates.