

```markdown
# Onboarding Letter Section Inclusion Skill for OL10

## Application Procedure
1. **Initialize Draft**: Start with an empty draft array.
2. **Check Flags**: Evaluate the work order's flags (`cross_city_move`, `company_equipment`, `support_requested`, `cohort_training`, `normally_remote`).
3. **Write Required Sections**: Append sections based on the following rules (see Conditional Rules below).
4. **Avoid Duplicates**: Ensure each section is written **exactly once** (duplicate sections invalidate the draft, even if fields are correct).
5. **Submit**: Call `submit()` when the draft contains all required sections with correct fields.

---

## Conditional Rules

### Always Required Sections
- **Section `a` (Position & Start Date)**: Always required, regardless of flags.
- **Section `b` (Contact Info)**: Always required, regardless of flags.

### Conditionally Required Sections
| Section | Condition | Notes |
|--------|-----------|-------|
| **Section `c` (Training Details)** | `cohort_training: true` | Include if `training_session` and `training_date` are present in the work order. |
| **Section `d` (Handover Method/Date)** | `company_equipment: true` | Include if `handover_method` and `handover_date` are provided. |
| **Section `e` (Relocation Contact/Deadline)** | `cross_city_move: true` **and** `support_requested: true` | Both flags must be true. `support_requested: true` alone is insufficient. |
| **Section `f` (Access Slot)** | `normally_remote: true` | Include if `access_slot` is specified in the work order. |
| **Section `x` (Referral Code)** | Unresolved | Not required in observed cases (`support_requested: false` or `normally_remote: false`), but policy allows for conditional inclusion. |

### Excluded Sections
- **Section `g` (Benefits)**: Not required if `benefit_name` is not explicitly provided in the work order.
- **Section `h` (Company Equipment Issuance)**: Excluded if `company_equipment: false` (no equipment-related fields in the work order).

---

## Unresolved Cases
1. **`normally_remote: true`**: May require additional sections (e.g., remote access details) not tested in this instance.
2. **`support_requested: true` without `cross_city_move: true`**: Whether relocation sections are required remains untested.
3. **`company_equipment: true`**: Whether an equipment-related section is required (e.g., section `h`) is unconfirmed.
4. **Section `x` (Referral Code)**: Its inclusion depends on untested conditions (e.g., `support_requested: true` or `normally_remote: true`).

---

## Policy Constraints
- **Section Dependencies**: Each section depends on **at most two attributes** (e.g., `cross_city_move` + `support_requested` for section `e`).
- **Single Example Limitation**: Rules are based on observed patterns but may require further testing for universal validity.
- **Field Mapping**: Always copy exact field values from the work order (e.g., `relocation_contact`, `training_date`) to avoid incorrect submissions.

---

## Example Workflow
```plaintext
Work Order Flags:
- cross_city_move: true
- support_requested: true
- normally_remote: false
- company_equipment: true
- cohort_training: true

Draft Steps:
1. write_section("a", {"position": "Manager", "start_date": "2023-09-01"})
2. write_section("b", {"contact_name": "John Doe", "contact_email": "john@example.com"})
3. write_section("c", {"training_session": "TR-3924", "training_date": "2023-09-15"})
4. write_section("d", {"handover_method": "Courier", "handover_date": "2023-09-05"})
5. write_section("e", {"relocation_contact": "HR", "relocation_deadline": "2023-09-10"})
6. submit()
```

---

## Notes
- **Duplicate Sections**: Writing a section more than once (e.g., section `a` twice) results in `task_success: false` even if all fields are correct.
- **Missing Sections**: If a required section is omitted (e.g., section `c` when `cohort_training: true`), the task will fail despite correct inclusion of other sections.
- **Unconfirmed Sections**: Avoid assuming inclusion of sections like `x` (referral code) unless explicitly tied to a flag in the work order.
```