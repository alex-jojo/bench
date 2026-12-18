

## Required Sections
- **a** (Appointment): Always required
- **b** (Onboarding contact): Always required
- **c** (Training schedule): Required if `cohort_training` is true
- **d** (Equipment handover): Required if `company_equipment` is true or `cross_city_move` is true
- **e** (Relocation support): Required if `support_requested` is true or `cross_city_move` is true
- **f** (Remote access): Required if `normally_remote` is true
- **x** (Referral award): Never required
- **y** (Anniversary benefit): Never required

## Selection Rules
- **a/b**: Always required
- **c**: `cohort_training == true`
- **d**: `company_equipment == true` or `cross_city_move == true`
- **e**: `support_requested == true` or `cross_city_move == true`
- **f**: `normally_remote == true`
- **x/y**: Never required

## State Transitions
- **add_section(a/b)**: Always valid (reward 1)
- **add_section(c/d/e/f)**: Valid if fact condition is met (reward 1 if valid, 0 otherwise)
- **add_section(x/y)**: Always invalid (reward 0)

## Dependency Checks
- **a/b**: No prerequisites
- **c**: Requires `cohort_training == true`
- **d**: Requires `company_equipment == true` or `cross_city_move == true`
- **e**: Requires `support_requested == true` or `cross_city_move == true`
- **f**: Requires `normally_remote == true`
- **x/y**: No valid conditions
