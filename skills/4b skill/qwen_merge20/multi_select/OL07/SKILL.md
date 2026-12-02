

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Determine required sections** based on the employee's attributes and the policy's fixed rules.
2. **Include sections** only if their inclusion is explicitly mandated by the attributes or policy.
3. **Verify field values** match the reference data for each included section.
4. **Submit** the draft only when it contains exactly one copy of each required section with correct fields.

---

## Conditional Rules

### Always Required Sections
- **Section a (Position/Start Date)**: Always required. Include `position` and `start_date` fields.
- **Section b (Contact Info)**: Always required. Include `contact_name` and `contact_email` fields.

### Conditionally Required Sections
- **Section c (Training)**: Include if `cohort_training` is true. Include `training_session` and `training_date` fields.
- **Section d (Handover)**: Include if `company_equipment` is true. Include `handover_method` and `handover_date` fields. **Excluded if** `support_requested` is false.
- **Section e (Relocation)**: Include if `support_requested` is true. Include `relocation_contact` and `relocation_deadline` fields. **Included even if** `cross_city_move` is false.
- **Section f (Access Slot)**: Include if `normally_remote` is true. Include `access_slot` field.

### Unresolved Cases
- **Section x (Referral Code)**: Not required under the current attributes. Inclusion may lead to task failure (e.g., in R01, R02, R18).
- **Section g (Benefit Name)**: Not included in the draft. Its inclusion is untested and not required by the attributes.
- **Section d (Handover)**: Policy does not explicitly clarify if `company_equipment` alone mandates inclusion when `support_requested` is false.
- **Section e (Relocation)**: Policy does not explicitly tie `cross_city_move` to section e, but it is included when `support_requested` is true.

---

## Field Accuracy Rules
- All fields in included sections must match the reference data exactly.  
- **Incorrect field values** in required sections (e.g., `relocation_contact` in R12, R16) result in task failure, even if the section is otherwise correct.

---

## Unresolved Alternatives
- **Company Equipment (company_equipment = true)**: Does it require a specific section (e.g., "equipment_provision")? The policy does not explicitly address this.
- **Normally Remote (normally_remote = true)**: Does it require section f (access slot) regardless of other attributes? The policy does not explicitly confirm this.
- **Cross-City Move (cross_city_move = true)**: Does it require section e (relocation) even if `support_requested` is false? The policy does not explicitly confirm this.

---

## Policy Exceptions
- **Duplicates**: Including more than one copy of a required section (e.g., section a in R19) results in task failure.
- **Unnecessary Sections**: Including sections not required by attributes (e.g., section x in R02, R18) results in task failure.
- **Field Errors**: Incorrect field values in required sections (e.g., `relocation_contact` in R12, R16) result in task failure.

---

## Final Notes
- **Task Success**: Only confirmed if all required sections are included once with correct fields.
- **Submission**: Only call `submit()` when the draft meets the exact criteria.
- **Unverified Cases**: The policy does not resolve conflicts between attributes (e.g., `company_equipment` and `support_requested`) or untested scenarios (e.g., section x).
```