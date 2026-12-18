

## Required Sections
- **a** (Appointment): Always required
- **b** (Onboarding contact): Required if `cross_city_move == true`
- **c** (Training schedule): Always required
- **d** (Equipment handover): Always required
- **e** (Relocation support): Required if `support_requested == true`
- **f** (Remote access): Required if `normally_remote == true`
- **x** (Referral award): Required if `cross_city_move == true AND support_requested == true`
- **y** (Anniversary benefit): Required if `cross_city_move == true AND normally_remote == true`

## Decision Logic
1. **a** must be added first (always required)
2. **b** is required only when `cross_city_move == true`
3. **c** is always required
4. **d** is always required
5. **e** is required only when `support_requested == true`
6. **f** is required only when `normally_remote == true`
7. **x** is required only when `cross_city_move == true AND support_requested == true`
8. **y** is required only when `cross_city_move == true AND normally_remote == true`

## Validation Rules
- If `cross_city_move == true` and **b** is missing → failure
- If **c** is missing → failure
- If **d** is missing → failure
- If `support_requested == true` and **e** is missing → failure
- If `normally_remote == true` and **f** is missing → failure
- If `cross_city_move == true AND support_requested == true` and **x** is missing → failure
- If `cross_city_move == true AND normally_remote == true` and **y** is missing → failure

## Reward Constraints
- **a** always grants +1 reward
- **b** grants +1 only if `cross_city_move == true`
- **c** always grants +1 reward
- **d** always grants +1 reward
- **e** grants +1 only if `support_requested == true`
- **f** grants +1 only if `normally_remote == true`
- **x** grants +1 only if `cross_city_move == true AND support_requested == true`
- **y** grants +1 only if `cross_city_move == true AND normally_remote == true`
