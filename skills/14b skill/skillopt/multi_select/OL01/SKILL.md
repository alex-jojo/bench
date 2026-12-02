

## Section Inclusion Rules
- **Always include** sections `a` (position/start date) and `b` (contact information)
- **Include section `c`** (training session/date) if `cohort_training` is true
- **Include section `d`** (handover method/date) if `company_equipment` is true
- **Include section `e`** (relocation contact/deadline) if `support_requested` is true
- **Include section `f`** (access slot) if `normally_remote` is true

## Field Value Accuracy
Copy all field values directly from the work order's reference data without modification. Verify dates, names, and codes match the provided reference exactly.

## Duplicate Section Prevention
Before adding a section, check the draft to ensure it is not already present. Duplicate sections earn zero credit and must be avoided entirely.

## Section Inclusion Policy
Before writing any section, cross-reference the policy rules to confirm it is required based on the employee's flags. Only include sections explicitly required by the policy for the current work_order.
