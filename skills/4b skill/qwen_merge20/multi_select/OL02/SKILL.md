

```markdown
# Onboarding Letter Preparation Skill

## Application Procedure
1. **Initialize** an empty draft.
2. **Evaluate** the work order attributes to determine required sections.
3. **Write** each required section using `write_section(section, fields)` with correct field values from the work order.
4. **Submit** the draft when it contains exactly one copy of every required section with correct fields.

## Conditional Rules

### Always Required Sections
- **Section a (Position & Start Date)**: Always required. Include `position` and `start_date` fields.

### Required Based on Attributes
- **Section b (Contact Info)**: Always required. Include `contact_name` and `contact_email` fields.
- **Section d (Handover Details)**: Required when `cross_city_move` is **true**. Include `handover_method` and `handover_date`.
- **Section e (Relocation Contact & Deadline)**: Required when `cross_city_move` is **true**, regardless of `support_requested`. Include `relocation_contact` and `relocation_deadline`.
- **Section c (Training Session & Date)**: Required when `cohort_training` is **true**. Include `training_session` and `training_date`.
- **Section f (Access Slot)**: Required when `normally_remote` is **true**. Include `access_slot`.

### Excluded Based on Attributes
- **Section c (Training)**: Excluded if `cohort_training` is **false**.
- **Section e (Relocation)**: Excluded if `cross_city_move` is **false** and `support_requested` is **false**.
- **Section g (Benefit Name)**: Excluded unless explicitly required by untested policy rules.

### Policy Enforcement
- **No Duplicates**: Each section must appear exactly once. Duplicate sections invalidate the draft.
- **Field Accuracy**: All fields must match the work order's values. Incorrect fields result in task failure.

## Unresolved Cases
1. **Training Section (c)**: Conflicting evidence exists. When `cross_city_move` is **true**, training may be excluded even if `cohort_training` is **true**.
2. **Relocation Section (e)**: While `cross_city_move` is **true**, `support_requested` being **false** does not exclude `section e` per policy. This remains untested.
3. **Access Slot (f)**: `normally_remote` is **true**, but the draft may include an incorrect date. Policy does not clarify if `access_slot` depends on other attributes.

## Example Workflow
```python
if cross_city_move:
    write_section("d", {"handover_method": "desk pickup", "handover_date": "2027-08-06"})
    write_section("e", {"relocation_contact": "Jo Vale", "relocation_deadline": "2027-11-29"})
if cohort_training:
    write_section("c", {"training_session": "TR-4809", "training_date": "2027-11-30"})
if normally_remote:
    write_section("f", {"access_slot": "2027-11-29"})
write_section("a", {"position": "Office Coordinator", "start_date": "2027-08-09"})
write_section("b", {"contact_name": "Alex Reed", "contact_email": "alex.reed@example.org"})
submit()
```

## Notes
- **Policy Ambiguity**: Sections like `g` (benefit name) may require further clarification.
- **Duplicate Handling**: The policy strictly enforces one copy per section. Duplicates result in task failure.
- **Field Conflicts**: Incorrect values in required sections (e.g., `access_slot`) invalidate the draft, even if other sections are correct.

This skill synthesizes all supported rules, resolves conflicts where possible, and highlights unresolved cases for further investigation.
```