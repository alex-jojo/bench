

## Final Selection Rules

- **Always Required**:
  - a (Appointment)
  - x (Referral award)
  - y (Anniversary benefit)
  - f (Remote access)

- **Conditionally Required**:
  - c (Training schedule): When cohort_training=true
  - d (Equipment handover): When company_equipment=true AND cross_city_move=false
  - e (Relocation support): When support_requested=true
  - b (Onboarding contact): When cohort_training=true

- **Excluded Options**:
  - No exclusions beyond conditional requirements.

## Conditional Dependencies

- add_section('a') requires no inputs.
- add_section('c') requires cohort_training=true.
- add_section('d') requires company_equipment=true AND cross_city_move=false.
- add_section('e') requires support_requested=true.
- add_section('f') requires no inputs.
- add_section('b') requires cohort_training=true.

Invalid sections (none) must not be added under any conditions.

## State Transitions

- Adding 'a', 'x', 'y', 'f' always appends to draft.
- Adding 'c' appends to draft only if cohort_training=true.
- Adding 'd' appends to draft only if company_equipment=true AND cross_city_move=false.
- Adding 'e' appends to draft only if support_requested=true.
- Adding 'b' appends to draft only if cohort_training=true.

Invalid sections (none) must not be added under any conditions.
