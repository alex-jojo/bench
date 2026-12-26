

## Universal Section Requirements
- **Section a** (position/start date) is always required
- **Section b** (contact information) is always required
- **Section f** (access slot) is always required

## Section Inclusion Rules

- **Section c** (training details) is required if `cohort_training` is true.
- **Section d** (handover info) is required if `company_equipment` or `cross_city_move` is true.
- **Section e** (relocation details) is required if `support_requested` is true.

## Rule: Avoid Duplicates
Before writing a section, check if it already exists in the draft. If present, skip writing it again to avoid invalidating the letter.

## Field Value Mapping
- Map fields directly from work order reference data
- Never modify field values, only copy them verbatim from the reference object
