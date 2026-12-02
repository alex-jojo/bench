

## Section Inclusion Rules

Evaluate each section based on these flag conditions:
- **Section a** (position/start_date): Always required
- **Section b** (contact info): Always required
- **Section c** (training): Required if `cohort_training` is true
- **Section d** (handover): Required if `company_equipment` is true
- **Section e** (relocation): Required if `cross_city_move` or `support_requested` is true
- **Section f** (access slot): Always required
- **Section x** (referral): Required if `support_requested` is true AND `normally_remote` is true

## Field Value Validation
When writing a section, copy field values directly from the work order's reference data. Verify exact field names and values match the reference to avoid errors. For example:
- `access_slot` must come from `reference.access_slot`
- Verify all fields in a section match the exact keys in the reference data
- Double-check no fields are fabricated or taken from incorrect sources

## Avoid Duplicate Sections
Before writing a section, check the current draft to ensure it is not already present. Duplicate sections earn zero credit and invalidate the draft.

## Section Filtering
Skip sections that do not apply to the current work_order based on the policy's attribute requirements. Avoid including irrelevant sections that would reduce letter accuracy.
