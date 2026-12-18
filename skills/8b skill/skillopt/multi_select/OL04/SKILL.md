

## Required Sections

- **a** (Appointment): Always required
- **b** (Onboarding contact): Required if `cross_city_move == true`
- **c** (Training schedule): Required if `company_equipment == true` and `normally_remote == true`
- **d** (Equipment handover): Required if `company_equipment == false`
- **e** (Relocation support): Required if `cross_city_move == true` and `support_requested == false`
- **f** (Remote access): Required if `normally_remote == false`
- **x** (Referral award): Required if `support_requested == false` or `cross_city_move == false`
- **y** (Anniversary benefit): Required if `normally_remote == true`

## Selection Rules

1. Always add **a** (Appointment)
2. Add **b** (Onboarding contact) if `cross_city_move == true`
3. Add **c** (Training schedule) if `company_equipment == true` and `normally_remote == true`
4. Add **d** (Equipment handover) if `company_equipment == false`
5. Add **e** (Relocation support) if `cross_city_move == true` and `support_requested == false`
6. Add **f** (Remote access) if `normally_remote == false`
7. Add **x** (Referral award) if `support_requested == false` or `cross_city_move == false`
8. Add **y** (Anniversary benefit) if `normally_remote == true`
