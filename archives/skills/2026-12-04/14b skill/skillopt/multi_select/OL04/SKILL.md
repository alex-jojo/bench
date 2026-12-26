

## Section Inclusion Rules

- **Section f (access_slot)** is required **only if** `normally_remote` is true.
- **Section c (training)** is required **only if** `cohort_training` is true.
- **Section e (relocation)** is required **only if** `cross_city_move` is true **and** `support_requested` is true.
- **Section x (referral_code)** is required **only if** `referral_code` exists in the reference data.
- Always include **position details** section regardless of flags.

## Direct Field Mapping
Copy field values directly from work_order.reference without modification or interpretation. Verify field names match exactly between the section definition and reference data. Never add or omit fields for any section.

## Duplicate Section Prevention
Before writing a section, check if it already exists in the draft. If present, skip writing to avoid duplicate entries which invalidate the entire letter.

## Field Validation Rules

- Always copy **exact values** from the work order reference for fields like `access_slot`.
- Verify date formats (YYYY-MM-DD) match the reference data before writing sections.
