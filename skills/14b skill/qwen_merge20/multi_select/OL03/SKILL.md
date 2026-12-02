

# Onboarding Section Inclusion Skill

## Application Procedure

1. **Always Include**:
   - **Section a** (Position & Start Date): Required by default. Always append this section with `position` and `start_date` fields from the work order.
   - **Section b** (Contact Info): Required by default. Always append this section with `contact_name` and `contact_email` fields.

2. **Conditional Inclusions**:
   - **Section c** (Training Details): Append this section **only if** `cohort_training` is **true**. Include `training_session` and `training_date` fields. *(Note: Some evidence suggests this may also depend on the presence of `training_session` in the reference data, but this is unconfirmed.)*
   - **Section d** (Handover Method & Date): Append this section **only if** `company_equipment` is **true**. Include `handover_method` and `handover_date` fields. *(Evidence supports this, but further testing is needed to confirm the dependency.)*
   - **Section e** (Relocation Support): Append this section **only if** `support_requested` is **true** **or** `cross_city_move` is **true**. Include `relocation_contact` and `relocation_deadline` fields. *(Some sources suggest both flags must be true, while others indicate either may suffice. This remains unresolved.)*
   - **Section f** (Access Slot): Append this section **only if** `normally_remote` is **true**. Include `access_slot` field. *(This is confirmed by multiple successful cases.)*

3. **Exclusions**:
   - **Section x** (Referral Code): **Never include** this section. It was explicitly excluded in R02 and R06.
   - **Section g** (Benefit Name): **Include only if** `benefit_name` is present in the work order. *(Unconfirmed; no clear rule exists for this section.)*

4. **Duplicate Handling**:
   - **Never append duplicate sections**. Duplicates invalidate the draft (e.g., R19). Ensure each section is appended **only once**.

5. **Field Accuracy**:
   - All fields must match the work order exactly. Incorrect values (e.g., wrong `access_slot` date in R04) result in failed sections, even if the section is correctly included.

---

## Conditional Rules

| Section | Condition | Fields to Include |
|--------|-----------|-------------------|
| a      | Always required | `position`, `start_date` |
| b      | Always required | `contact_name`, `contact_email` |
| c      | `cohort_training` = true | `training_session`, `training_date` |
| d      | `company_equipment` = true | `handover_method`, `handover_date` |
| e      | `support_requested` = true **or** `cross_city_move` = true | `relocation_contact`, `relocation_deadline` |
| f      | `normally_remote` = true | `access_slot` |

---

## Unresolved Cases

- **Section c (Training Details)**: Is it required if `training_session` is present in the reference data, even if `cohort_training` is false? This is unconfirmed.
- **Section e (Relocation Support)**: Does it require **both** `support_requested` and `cross_city_move` to be true, or is either sufficient? This remains unresolved.
- **Section g (Benefit Name)**: Is it required if `benefit_name` is present? No conclusive evidence exists.
- **Company Equipment Section**: Is a dedicated section required for `company_equipment`? No section was included in R01 despite `company_equipment` being true, suggesting it may be handled elsewhere or untested.

---

## Policy Constraints

- Each section may depend on **at most two attributes** (e.g., `support_requested` and `cross_city_move` for section e).
- **Duplicate sections** (e.g., section a in R19) invalidate the draft entirely.
- **Field accuracy** is mandatory for all sections; even a single incorrect field (e.g., `access_slot` in R04) causes the section to fail.

---

## Example Workflow

1. Parse the work order for flags (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`).
2. Append **sections a** and **b** unconditionally.
3. If `cohort_training` is true, append **section c** with `training_session` and `training_date`.
4. If `company_equipment` is true, append **section d** with `handover_method` and `handover_date`.
5. If `support_requested` is true **or** `cross_city_move` is true, append **section e** with `relocation_contact` and `relocation_deadline`.
6. If `normally_remote` is true, append **section f** with `access_slot`.
7. **Do not include** sections x or g unless explicitly required.
8. Submit the draft only after all required sections are appended **once** with **correct field values**.