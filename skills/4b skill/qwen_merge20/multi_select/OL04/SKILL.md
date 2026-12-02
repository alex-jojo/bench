

```markdown
# Onboarding Letter Preparation Skill

## Application Procedure
1. **Start with an empty draft**.
2. **Append sections** based on the following rules, ensuring each required section appears exactly once with correct field values.
3. **Submit** the draft only when it contains all required sections with correct fields.

## Conditional Rules

### Required Sections
- **Section a (Position & Start Date)**  
  - **Always required**. Include `position` and `start_date` from the work order.

- **Section b (Contact Info)**  
  - **Always required**. Include `contact_name` and `contact_email` from the work order.

- **Section c (Training)**  
  - **Required if `cohort_training` is true**. Include `training_session` and `training_date` from the work order.

- **Section e (Relocation)**  
  - **Required if `support_requested` is true**. Include `relocation_contact` and `relocation_deadline` from the work order.

- **Section f (Access Slot)**  
  - **Required if `normally_remote` is true**. Include `access_slot` from the work order.

### Conditional Sections
- **Section d (Handover Method)**  
  - **Required if `cross_city_move` is true and `support_requested` is true**. Include `handover_method` and `handover_date` from the work order.  
  - **Uncertain**: If `cross_city_move` is true and `support_requested` is false, the inclusion of section d is unresolved (evidence from R06 shows it may be excluded, but R02 shows it may be included when `support_requested` is true).

### Excluded Sections
- **Section g (Benefit Info)**  
  - **Not required** unless explicitly tied to `normally_remote` or `support_requested` (evidence from R03 and R08 shows it may be omitted).

- **Section d (Handover Method)**  
  - **Not required if `cross_city_move` is false and `support_requested` is false** (evidence from R06 shows it may be excluded).

## Field Accuracy
- All fields in required sections must match the work order exactly.  
- **Incorrect field values** (e.g., wrong date in section f) result in task failure, even if section IDs are correct.

## Unresolved Cases
1. **Section d (Handover Method)**:  
   - Conflicting evidence:  
     - R01: Required when `support_requested` is true.  
     - R06: Excluded when `cross_city_move` is true and `support_requested` is false.  
   - **Uncertain**: Whether section d is required when `cross_city_move` is true and `support_requested` is false.

2. **Section g (Benefit Info)**:  
   - Reference data includes it, but no clear policy links it to attributes.  
   - **Uncertain**: Whether it is required when `normally_remote` is true.

## Policy Enforcement
- **Duplicates**: Section a was included twice in R03, leading to task failure. Only one copy of each required section is allowed.
- **Field Values**: Correct field values are critical for task success. Incorrect values (e.g., future date in section f) invalidate the draft.

## Example Workflow
```python
write_section("a", {"position": "Office Coordinator", "start_date": "2027-08-09"})
write_section("b", {"contact_name": "Alex Reed", "contact_email": "alex.reed@example.org"})
write_section("c", {"training_session": "TR-8390", "training_date": "2027-08-06"})
write_section("e", {"relocation_contact": "Pat North", "relocation_deadline": "2027-08-16"})
write_section("f", {"access_slot": "2027-08-09 09:30 UTC"})
```

## Final Submission
Call `submit()` only when the draft contains exactly one copy of each required section with correct fields. Do not include unneeded sections or duplicate sections.
```python
submit()
```