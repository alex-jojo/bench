

```markdown
# Onboarding Letter Section Inclusion Skill (OL09)

## Application Procedure

1. **Identify Required Sections**:  
   Use the five attributes (`cross_city_move`, `support_requested`, `company_equipment`, `normally_remote`, `cohort_training`) to determine which sections from the catalog must be included in the letter.

2. **Write Sections with Correct Fields**:  
   For each required section, call `write_section(section, fields)` with **exactly** the fields listed for that section and their values from the work order. **Never** add or omit fields.

3. **Avoid Duplicates**:  
   Each section must be written **exactly once**. Duplicate sections earn zero credit (R03, R11).

4. **Submit When Ready**:  
   Call `submit()` only when the draft contains **all required sections** with **correct fields** and **no duplicates**.

---

## Conditional Rules

### Always Required Sections
- **Section a** (Position/Start Date): Always included regardless of attributes (R04, R07, R14, R17, R19, R20).
- **Section b** (Contact Info): Always included regardless of attributes (R04, R07, R14, R17, R19, R20).

### Conditionally Required Sections
- **Section c** (Training Details): Required if `cohort_training` is **true** (R06, R07, R08, R17, R19).
- **Section d** (Handover Details): Required if `company_equipment` is **true** (R07, R14, R17, R19).  
  - *Unresolved*: May also depend on `cross_city_move` or `normally_remote` (R11, R13).
- **Section e** (Relocation Contact/Deadline): Required if `cross_city_move` is **true** (R01, R05, R07, R17).  
  - *Unresolved*: Some sources suggest it may also require `support_requested` to be **true** (R05, R17).
- **Section f** (Access Slot): Required if `normally_remote` is **true** (R06, R07, R11, R14, R19).  
  - *Field Accuracy*: Must match the `access_slot` field **exactly** from the work order (R16, R20).

### Excluded Sections
- **Section x** (Referral Code): Excluded if `normally_remote` is **true** (R18).  
  - *Unresolved*: May be required if `normally_remote` is **false** or in combination with other attributes (R02, R06).

---

## Unresolved Cases

1. **Section e** (Relocation Details):  
   - Conflict: Some sources require `cross_city_move: true` alone (R01, R07), while others suggest `cross_city_move: true` **and** `support_requested: true` (R05, R17).  
   - *Action*: Include section e if `cross_city_move: true`. If `support_requested: true` is also present, confirm with additional data.

2. **Section d** (Handover Details):  
   - *Unresolved Dependency*: Whether `company_equipment: true` alone is sufficient, or if `normally_remote` or `cross_city_move` also influence inclusion (R11, R13).

3. **Section f** (Access Slot):  
   - *Unresolved Dependency*: Whether `normally_remote: true` is the sole condition, or if other attributes (e.g., `company_equipment`, `cohort_training`) may also trigger it (R11, R13).

4. **Section x** (Referral Code):  
   - *Unresolved Dependency*: Whether `normally_remote: true` **excludes** it (R18) or if it may be required in other scenarios (R02, R06).

---

## Policy Constraints

- **Field Accuracy**: All fields must match the work order **exactly**. A single incorrect field invalidates the entire letter (R16, R20).
- **Section Dependencies**: Each section depends on **at most two attributes** (per policy). Avoid assuming dependencies beyond this.
- **No Unnecessary Sections**: Only include sections explicitly required by the rules. Adding unneeded sections (e.g., section x when `normally_remote: true`) earns zero credit (R02, R18).

---

## Example Workflow

1. Check attributes:  
   - `cross_city_move: true` → Include **section e**.  
   - `company_equipment: true` → Include **section d**.  
   - `normally_remote: true` → Include **section f**.  

2. Write sections a, b, d, e, f with exact fields from the work order.  

3. Submit the draft.  
   - If all fields match and no duplicates, task success is likely.  
   - If any field is incorrect, resubmit after fixing.
```