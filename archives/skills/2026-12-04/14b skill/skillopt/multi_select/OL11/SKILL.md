

## Section Inclusion Rules

- **Always include** sections `a` (position/start date) and `b` (contact information) as they appear in every successful trajectory.
- **Always include** section `f` (access slot) as it is present in all completed letters.
- **Include section d** (handover method/date) **only when** `company_equipment` is true.
- **Include section e** (relocation contact/deadline) **only when** `cross_city_move` is true.

## Prevent Duplicate Sections
Before writing a section, check the current draft to ensure it does not already contain that section ID. Duplicates earn zero credit.

## Verify Field Accuracy
Always copy field values directly from the work order's reference data. Double-check dates, names, and codes for typos or mismatches before writing a section.

## Final Validation Before Submission
Before calling submit(), ensure the draft contains exactly one copy of every required section, with all fields correct. Use the reward feedback to identify missing or incorrect sections.
