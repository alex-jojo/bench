

# Onboarding Letter Preparation Skill

## Application Procedure

1. **Always Include Sections a and b**  
   - **Section a (Position & Start Date)**: Required unconditionally. Use `work_order.reference.position` and `start_date`.  
   - **Section b (Contact Information)**: Required unconditionally. Use `contact_name` and `contact_email` from `work_order.reference`.

2. **Conditionally Include Sections Based on Flags**  
   - **Section c (Training Details)**: Include if `cohort_training: true`. Use `training_session` and `training_date` from `work_order.reference`.  
   - **Section d (Handover Method & Date)**: Include if `company_equipment: true`. Use `handover_method` and `handover_date` from `work_order.reference`.  
   - **Section e (Relocation Contact & Deadline)**: Include if `support_requested: true`. Use `relocation_contact` and `relocation_deadline` from `work_order.reference`.  
   - **Section f (Access Slot)**: Include if `normally_remote: true`. Use `access_slot` from `work_order.reference`.

3. **Field Accuracy**  
   - Ensure all fields in included sections match the exact values in `work_order.reference`. Incorrect values (e.g., `access_slot` mismatch) cause task failure.

4. **Submission**  
   - Call `submit()` only when all required sections are included with correct fields. No extra or duplicate sections allowed.

---

## Conditional Rules

| Section | Condition | Required Fields | Notes |
|--------|-----------|------------------|-------|
| **a** | Always | `position`, `start_date` | Universal requirement. |
| **b** | Always | `contact_name`, `contact_email` | Universal requirement. |
| **c** | `cohort_training: true` | `training_session`, `training_date` | Confirmed in R02, R03, R17. |
| **d** | `company_equipment: true` | `handover_method`, `handover_date` | Confirmed in R01, R03, R17. |
| **e** | `support_requested: true` | `relocation_contact`, `relocation_deadline` | Confirmed in R01, R07, R15. May also depend on `cross_city_move` (untested). |
| **f** | `normally_remote: true` | `access_slot` | Confirmed in R03, R09, R16. Field accuracy critical (R04, R08). |

---

## Unresolved Cases

1. **Section e Dependency**:  
   - Unclear whether `cross_city_move: true` alone or in combination with `support_requested: true` triggers section e. Confirmed in R07 that `support_requested: true` alone is sufficient, but `cross_city_move`'s role remains untested.

2. **Section c for `company_equipment: true`**:  
   - Some sources (e.g., R14) suggest a missing equipment-related section when `company_equipment: true`, but no explicit section ID is defined. Section d is tied to `company_equipment`, but other sections (e.g., equipment issuance) may be required (unconfirmed).

3. **Section f for `normally_remote: false`**:  
   - Policy does not clarify whether `normally_remote: false` excludes section f or if it is required for on-site employees. Unconfirmed in R05, R18.

4. **Section g (Remote Work Setup)**:  
   - Mentioned in R13 as required when `normally_remote: true`, but no explicit catalog mapping to a section ID. Unclear if it overlaps with section f or is a separate section.

---

## Key Caveats

- **Field Errors Over Section Omissions**: A task may fail due to incorrect field values (e.g., `access_slot` in R04, R08) even if all required sections are included. Always verify field values against `work_order.reference`.
- **Policy Ambiguity**: The policy allows sections to depend on up to two attributes, but combinations (e.g., `support_requested` + `cross_city_move`) are untested. Avoid assuming universal rules from single examples.
- **Unconfirmed Sections**: Sections like `c` (training) or `g` (remote setup) may be required under untested conditions (e.g., `cohort_training: true` or `normally_remote: false`). Verify against the full catalog.