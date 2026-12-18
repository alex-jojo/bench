

## Required Section Rules

### Always Add
- `a` (Appointment)
- `y` (Anniversary benefit)

### Conditional Additions
1. **Add** `b` (Onboarding contact) and `c` (Training schedule) if `cross_city_move == true`
2. **Add** `d` (Equipment handover) if `company_equipment == true` OR `company_equipment == false` AND `normally_remote == false`
3. **Add** `e` (Relocation support) if `cross_city_move == true` OR `support_requested == true`
4. **Add** `f` (Remote access) if `normally_remote == false` AND `company_equipment == false`
5. **Add** `x` (Referral award) if `support_requested == true` OR `normally_remote == true`

### Exclusions
- No section may be added twice or omitted if required by conditions.
