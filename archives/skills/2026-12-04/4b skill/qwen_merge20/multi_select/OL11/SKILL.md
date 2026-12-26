

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Initialize Draft**: Start with an empty draft.
2. **Evaluate Flags**: Check the work order's flags: `cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`, and `company_equipment`.
3. **Include Required Sections**: Add sections based on the following rules, ensuring all fields match the reference values.
4. **Submit**: Call `submit()` only when the draft contains exactly one copy of every required section with correct fields.

---

## Conditional Rules

### **Always Required Sections**
- **Section a (Position & Start Date)**: Always included. Fields: `position`, `start_date`.

### **Conditional Required Sections**
1. **Section b (Contact Info)**: Always included. Fields: `contact_name`, `contact_email`.

2. **Section e (Relocation Details)**: Required if `cross_city_move: true`. Fields: `relocation_contact`, `relocation_deadline`.  
   - **Note**: Section e is included regardless of `support_requested` value.

3. **Section f (Access Slot)**: Required if `normally_remote: true`. Field: `access_slot` **must match the reference value** (`2027-10-04 11:00 UTC`).  
   - **Note**: Incorrect field values (e.g., `2028-07-17`) cause task failure.

4. **Section d (Handover Details)**: Required if `support_requested: true`. Fields: `handover_method`, `handover_date`.

5. **Section c (Training Session)**: Required if `cohort_training: true`. Fields: `training_session`, `training_date`.

6. **Section g (Benefit Name)**: Not required unless explicitly tied to attributes (e.g., `normally_remote: true`), but no evidence supports its inclusion.

---

## Unresolved Cases
- **Section d (Handover)**: May be required when `support_requested: true` and `cross_city_move: false`, but this is untested.
- **Section e (Relocation)**: May be required even if `support_requested: false`, but this is not confirmed.
- **Section g (Benefit)**: No clear policy rule links it to attributes like `normally_remote` or `support_requested`.
- **Section x (Referral Code)**: Not required unless explicitly tied to `support_requested`, but its inclusion is untested.

---

## Field Value Enforcement
- **Section f (Access Slot)**: Must use the reference value (`2027-10-04 11:00 UTC`). Any deviation causes task failure, even if the section is included.

---

## Policy Exceptions
- **Section a Duplication**: Only one copy of section a is allowed. Duplicate attempts fail, even if fields are correct.
- **Section c Exclusion**: Section c is excluded if `cohort_training: false`, even if the reference includes training fields.
- **Section d Exclusion**: Section d is excluded if `support_requested: false`, even if the reference includes handover details.

---

## Final Check
- **Task Success**: Only submit when all required sections are included with correct fields. Missing sections or incorrect fields result in `task_success: false`.
- **Unneeded Sections**: Including extra sections (e.g., `x`) causes task failure, even if fields are correct.
```