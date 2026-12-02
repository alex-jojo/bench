

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. Initialize an empty draft.
2. Write sections based on the following rules, using exact field values from the work order.
3. Submit only when all required sections are included with correct fields (no duplicates, no missing sections).

## Conditional Rules

### Always Required
- **Section "a" (Position/Start Date)**: Mandatory for all employees.
- **Section "b" (Contact Details)**: Mandatory for all employees.

### Conditional Requirements
- **Section "c" (Training)**: Required if `cohort_training` is **true**.
- **Section "e" (Relocation Info)**: Required if **either** `cross_city_move` or `support_requested` is **true**.
- **Section "f" (Access Slot)**: Required if `normally_remote` is **true**.
- **Section "d" (Handover Details)**: Required if `cross_city_move` is **true** (evidence from R01, R05, R14). **Unresolved**: May also depend on `company_equipment` or `support_requested`.

### Field Accuracy
- All fields in required sections must match the reference data exactly (e.g., `access_slot` must use the correct date from the reference). Incorrect values invalidate the section (see R04).

### Duplicate Sections
- Duplicates (e.g., writing "a" twice) are invalid and earn zero reward (R15). Only one copy of each required section is allowed.

## Unresolved Cases
1. **Section "d" Dependency**: While `cross_city_move` triggers section "d" (R01, R05, R14), its inclusion may also depend on `company_equipment` or `support_requested` (untested).
2. **Section "f" Conditions**: Section "f" is required when `normally_remote` is true (R02, R03, R06), but its inclusion may also depend on `company_equipment` (untested).
3. **Section "e" Conditions**: Some sources tie "e" to `support_requested` (R03, R07), while others link it to `cross_city_move` (R01, R05). The policy allows up to two attributes, but the exact combination remains unresolved.
4. **Section "x" (Referral Code)**: Included in some drafts but marked as unneeded (R02, R10). The policy does not clarify its conditions.

## Precedence
- Always required sections ("a", "b") take priority. If a conditional section conflicts with a required section, the conditional rule applies only if its condition is met.
- Field accuracy overrides section inclusion: a section with correct fields but wrong attribute conditions is invalid.

## Output Requirements
- Submit only when the draft contains **exactly one copy** of every required section with **all fields correct**.
- Reserve one call for submission. Extra or duplicate sections earn zero credit.
``` 

This skill synthesizes all 20 sources into executable rules, resolves conflicts by prioritizing evidence, and explicitly notes unresolved cases. It ensures field accuracy, avoids duplicates, and aligns with the policy's attribute-based inclusion criteria.