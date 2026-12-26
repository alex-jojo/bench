

## Section Inclusion Rules

- **Always include** sections `a` (position/start date) and `b` (contact info) as they are foundational to all onboarding letters.
- **Include section `c`** (training details) if `cohort_training` is true.
- **Include section `e`** (relocation info) if `support_requested` OR `cross_city_move` is true.
- **Include section `f`** (access slot) if `normally_remote` is true.

## Procedural Workflow

1. Write sections `a` and `b` first using the work order's position, start date, contact name, and email.
2. Check work order flags: add section `e` if `support_requested` or `cross_city_move` is true.
3. Add section `f` if `normally_remote` is true.
4. Add section `c` if `cohort_training` is true.
5. Call `submit()` only when all required sections are present with correct field values.

## Section Writing Protocol
Only write a section if: (1) it is required by policy rules, (2) it hasn't been written before, and (3) all its fields match the reference data exactly. Skip sections that are not required by policy, even if they appear in the reference.

## Section Field Mapping
For each required section, map its fields to the corresponding keys in the work_order's reference object. Ensure all required fields for the section are included with exact values from the reference.
