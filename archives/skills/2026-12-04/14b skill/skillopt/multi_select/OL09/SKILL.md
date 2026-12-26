

## Field Mapping Guidelines
- Copy field values directly from the work order's reference data for each section without modification.

## Submission Protocol
- Submit only after all required sections are correctly appended, ensuring no duplicates or missing fields.

## Core Section Inclusion Rules
- **Section a** (position/start_date) is always required.
- **Section b** (contact info) is always required.
- **Section d** (handover method/date) is required when `company_equipment` is true.

## Conditional Section Inclusion Rules
- **Section e** (relocation contact/deadline) is required if `cross_city_move` or `support_requested` is true.
- **Section f** (access slot) is required when `normally_remote` is true.
