

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Start with an empty draft**.
2. **For each section**, check the conditions based on the work order flags and reference data.
3. **Include a section** if it meets the required conditions and the work order provides the necessary fields.
4. **Avoid duplicates**: Each required section must appear exactly once with correct fields.
5. **Submit** the draft only when it contains exactly one copy of every required section with all fields correct.

---

## Conditional Rules

### **Section a (Position, Start Date)**
- **Always required**.
- **Include** if the work order provides `position` and `start_date`.

### **Section b (Contact Info)**
- **Always required**.
- **Include** if the work order provides `contact_name` and `contact_email`.

### **Section c (Training Session, Date)**
- **Required if** `cohort_training` is true.
- **Include** if the work order provides `training_session` and `training_date`.

### **Section d (Handover Method, Date)**
- **Required if** `cross_city_move` is true.
- **Include** if the work order provides `handover_method` and `handover_date`.

### **Section e (Relocation Contact, Deadline)**
- **Required if**:
  - `cross_city_move` is true, **or**
  - `support_requested` is true.
- **Include** if the work order provides `relocation_contact` and `relocation_deadline`.
- **Uncertain** if `support_requested` is true and `cross_city_move` is false (conflicting evidence in sources).

### **Section f (Access Slot)**
- **Required if** `normally_remote` is true.
- **Include** if the work order provides `access_slot`.

### **Section g (Benefit Name)**
- **Required if** `support_requested` is true.
- **Include** if the work order provides `benefit_name`.

---

## Unresolved Cases

1. **Section e (Relocation)**:
   - **Conflict**: Some sources say it is required when `support_requested` is true, even if `cross_city_move` is false. Others say it is only required if `cross_city_move` is true. This remains unresolved.

2. **Section c (Training)**:
   - **Uncertain** if it is required when `cross_city_move` is false. Some sources suggest it is not required, while others imply it may still be needed based on `cohort_training`.

3. **Section x (Referral Code)**:
   - **Not required** if `support_requested` is false, despite the reference data including it. The policy does not explicitly link `support_requested` to this section.

4. **Section f (Access Slot)**:
   - **Uncertain** if it is required when `normally_remote` is false. The policy does not explicitly define this.

---

## Policy Notes

- **Duplicates are invalid**: Each required section must appear exactly once with correct fields. A duplicate section results in a failed task.
- **Field accuracy is critical**: A section is only valid if all its fields are correct. Incorrect fields in a section result in a failed task, even if the section is included.
- **Reference data is mandatory**: All sections are included based on the reference sheet, but their inclusion depends on the work order flags and the policy.

---

## Example Workflow
1. **Check flags**:
   - `cohort_training`: true → include section c.
   - `cross_city_move`: true → include sections d and e.
   - `support_requested`: true → include section e.
   - `normally_remote`: true → include section f.
2. **Write sections** using `write_section(section, fields)` with correct fields from the work order.
3. **Submit** only when all required sections are included once with correct fields.

This skill ensures compliance with the policy and resolves conflicts based on the provided evidence, while noting unresolved cases for further clarification.
```