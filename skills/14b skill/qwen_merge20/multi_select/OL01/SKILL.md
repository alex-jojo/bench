

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Initialize Draft**: Start with an empty draft array.
2. **Write Required Sections**: Add each required section exactly once using `write_section(section, fields)`. Use the current work order's fields for each section.
3. **Check Conditional Requirements**:
   - Include **Section `a` (Position & Start Date)** always.
   - Include **Section `b` (Contact Info)** always.
   - Include **Section `d` (Handover Details)** always.
   - Include **Section `c` (Training Session & Date)** if `cohort_training` is true.
   - Include **Section `f` (Access Slot)** if `normally_remote` is true.
   - Include **Section `e` (Relocation Contact/Deadline)** if both `cross_city_move` and `support_requested` are true.
   - Exclude **Section `x` (Referral Code)** if `normally_remote` is true.
4. **Validate Fields**: Ensure all field values match the work order exactly (e.g., `access_slot` must use the correct date).
5. **Submit**: Call `submit()` only when the draft contains all required sections with correct fields, no duplicates, and no unneeded sections.

---

## Conditional Rules

### Always Required Sections
- **Section `a`**: Always included (observed in all successful episodes).
- **Section `b`**: Always included (observed in all successful episodes).
- **Section `d`**: Always included (observed in all successful episodes).

### Conditionally Required Sections
- **Section `c`**: Required if `cohort_training` is true (R03, R07, R10, R11, R12, R14, R15).
- **Section `f`**: Required if `normally_remote` is true (R02, R07, R10, R11, R12, R14, R15).
- **Section `e`**: Required if **both** `cross_city_move` and `support_requested` are true (R07, R10, R12, R18).

### Excluded Sections
- **Section `x`**: Not required if `normally_remote` is true (R02, R06).

---

## Unresolved Cases
1. **Company Equipment (`company_equipment: true`)**:
   - No confirmed section is required for `company_equipment: true` (R03, R07, R17). May require a new section not tested in this instance.

2. **Support Requested Without Cross-City Move (`support_requested: true` and `cross_city_move: false`)**:
   - Unclear if a section is required for relocation support (R06, R18). No evidence confirms or denies this case.

3. **Normally Remote (`normally_remote: true`)**:
   - Policy does not clarify whether other sections (e.g., remote setup) are excluded or required (R13, R18). Section `f` is required, but other dependencies remain untested.

4. **Section Uniqueness**:
   - Duplicate sections (e.g., section `a` written twice) invalidate the draft even if all fields are correct (R19). No policy confirms this as a universal rule.

---

## Policy Notes
- **Field Accuracy**: A single incorrect field (e.g., `access_slot`) invalidates the entire letter (R20).
- **Section Dependencies**: Sections may depend on up to two attributes (e.g., `cross_city_move` and `support_requested` for section `e`).
- **Unconfirmed Rules**: A single episode cannot establish "always" or "never" rules. For example, `company_equipment: true` may or may not require a section (R07, R17).

---

## Example Workflow
Given work order flags:
- `cohort_training: true`
- `normally_remote: true`
- `cross_city_move: false`
- `support_requested: true`
- `company_equipment: true`

**Required Sections**:
- `a`, `b`, `d` (always required)
- `c` (cohort_training: true)
- `f` (normally_remote: true)
- **No section `e`** (cross_city_move: false)
- **No section for company_equipment** (unresolved)

**Excluded Sections**:
- `x` (normally_remote: true)
```