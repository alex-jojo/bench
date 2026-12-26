

# Onboarding Letter Section Inclusion Skill (OL02)

## Application Procedure

1. **Initialize Draft**: Start with an empty draft. Use `write_section` for each required section, ensuring exact field values from the reference data.
2. **Check Flags**: Evaluate the five attributes (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`) to determine section inclusion.
3. **Include Required Sections**:
   - **Always Required**: Sections **a** (position/start date), **b** (contact info).
   - **Conditional Inclusion**:
     - **c** (training details) if `cohort_training` is **true**.
     - **d** (handover method/date) if `company_equipment` is **true**.
     - **e** (relocation contact/deadline) if **both** `cross_city_move` and `support_requested` are **true**.
     - **f** (access slot) if `normally_remote` is **true**.
     - **y** (benefit name) is **excluded** when `support_requested` is **true** (e.g., R05).
4. **Verify Field Accuracy**: Ensure all fields in each section match the reference data **exactly** (e.g., `access_slot` must use the correct date from the work order, not a typo).
5. **Avoid Duplicates**: Only include each section **once**; duplicates invalidate the draft (e.g., R15).
6. **Submit**: Use `submit()` only when all required sections are included with correct fields and no duplicates.

---

## Conditional Rules

| Section | Condition | Notes |
|--------|-----------|-------|
| **a** | Always required | No exceptions observed. |
| **b** | Always required | No exceptions observed. |
| **c** | `cohort_training` = true | Not required if `cohort_training` = false (e.g., R19). |
| **d** | `company_equipment` = true | Not required if `company_equipment` = false (e.g., R18). |
| **e** | `cross_city_move` = true **and** `support_requested` = true | Excluded if either flag is false (e.g., R09). |
| **f** | `normally_remote` = true | May also depend on `training_date` in reference data (e.g., R17). |
| **y** | `support_requested` = false | Excluded when `support_requested` = true (e.g., R05). |

---

## Unresolved Cases

1. **Section Dependencies**: The policy allows sections to depend on **at most two attributes**, but combinations (e.g., `normally_remote` + `cross_city_move`) are untested. For example:
   - Is section **f** (access slot) required when `normally_remote` = true **and** `company_equipment` = true?
   - Could `support_requested` = true independently require a relocation section (e.g., R09)?

2. **Section Exclusions**:
   - **Section x** (referral code) is present in the reference but never required (e.g., R14).
   - **Section g** (benefits) may be conditionally required but untested.

3. **Field Accuracy**:
   - Even if all sections are included, **incorrect field values** (e.g., `access_slot` = "2028-07-17" instead of "2027-07-12") invalidate the draft (e.g., R12).

4. **Policy Ambiguities**:
   - The policy does not clarify whether sections like **d** (handover) are required when `company_equipment` = false (e.g., R14).
   - Whether `normally_remote` = true triggers a remote work setup section (untested in all sources).

---

## Key Constraints

- **Duplicate Sections**: Any duplicate (e.g., section **a** written twice) earns **0 reward** for the second instance (e.g., R15).
- **Field Accuracy**: A single incorrect field in a required section invalidates the entire letter (e.g., R12).
- **Task Success**: The final submission must include **all required sections** with **correct fields** and **no duplicates** to achieve `task_success` = true.

---

## Example Workflow

1. **Observation**: `cohort_training` = true, `company_equipment` = true, `cross_city_move` = false, `support_requested` = true, `normally_remote` = true.
2. **Include Sections**:
   - **a**, **b** (always required).
   - **c** (cohort_training = true).
   - **d** (company_equipment = true).
   - **f** (normally_remote = true).
   - **e** is **excluded** because `cross_city_move` = false.
3. **Verify Fields**:
   - Ensure `training_date` in section **c** matches the reference.
   - Ensure `access_slot` in section **f** uses the exact date from the work order.
4. **Submit**: Use `submit()` after confirming all sections are included once with correct fields.

---

## Final Notes

This skill is **provisional** and based on 20 episodes. Some rules (e.g., section **e** inclusion) are **conditionally confirmed**, while others (e.g., field accuracy) are **non-negotiable**. Unresolved cases require further testing to validate attribute combinations and section dependencies.