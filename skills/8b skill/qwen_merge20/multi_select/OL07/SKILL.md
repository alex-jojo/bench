

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. Begin with an empty draft.
2. For each section, evaluate its inclusion based on the current observation and attribute values.
3. Write sections using `write_section(section, fields)` with exact field values from the work order.
4. Submit only when the draft contains exactly one copy of every required section with all fields correct.
5. Avoid duplicates or unneeded sections to prevent task failure.

## Conditional Rules
### Always Required
- **Section a (Position, Start Date)**: Always included.
- **Section b (Contact Name, Email)**: Always included.

### Conditional Inclusion
- **Section c (Training Session, Date)**: Required if `cohort_training` is **true**.
- **Section d (Handover Method, Date)**: Required if `company_equipment` is **true**.
- **Section e (Relocation Contact, Deadline)**: Required if `support_requested` is **true** (regardless of `cross_city_move`), or if `cross_city_move` is **true** (regardless of `support_requested`).
- **Section f (Access Slot)**: Required if `normally_remote` is **true**.

### Excluded Sections
- **Section e** is excluded if both `support_requested` and `cross_city_move` are **false**.
- **Section g (Referral Code)** and **Section h (Benefit Name)**: No clear rules; their inclusion is unresolved and should be omitted unless explicitly required by untested conditions.

### Special Cases
- **Section d** may also be required if `cross_city_move` is **true**, but this is untested.
- **Section e** may override other conditions (e.g., `support_requested` triggers it even if `cross_city_move` is false).
- **Section f** may also depend on `cohort_training` or `company_equipment`, but this is unconfirmed.

## Unresolved Cases
1. **Section g** and **h**: No attributes directly trigger their inclusion. They should be omitted unless explicitly required by untested rules.
2. **Section d** and **e**: Conflicting evidence exists. If `company_equipment` is **true**, `section d` may be required, but this is untested. Similarly, `section e` may be required based on `support_requested` or `cross_city_move`, but the exact dependency is unresolved.
3. **Section f** dependency: While `normally_remote` triggers it, `company_equipment` or `cross_city_move` may also influence its inclusion, but this is unconfirmed.

## Output Requirements
- **Required Sections**: Must include exactly one copy of all required sections with all fields correct.
- **Field Accuracy**: Incorrect field values (e.g., "2028-07-17" instead of "2027-07-26") invalidate the draft.
- **Duplicates**: Duplicate sections (e.g., writing `section a` twice) earn zero credit and invalidate the draft.
- **Unneeded Sections**: Omit sections not required by the rules (e.g., `section e` when `support_requested` is false and `cross_city_move` is false).

## Notes
- A single example cannot establish universal rules. For instance, `section d` may require `cross_city_move` instead of `company_equipment`, but this is untested.
- The policy allows sections to depend on up to two attributes, but the exact mapping for some sections (e.g., `section e`) remains unresolved.
- Task success depends on including all required sections with correct fields and avoiding unneeded or duplicate sections.
``` 

This skill synthesizes all supported rules, resolves conflicts by prioritizing clear conditions, and explicitly notes unresolved cases where further testing is needed. It ensures the agent follows the policy while acknowledging ambiguities in the data.