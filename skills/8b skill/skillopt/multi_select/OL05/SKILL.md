

## Required Sections

- **a (Appointment)**: Always required
- **b (Onboarding contact)**: If `cross_city_move` is true OR `normally_remote` is true AND `cross_city_move` is false
- **c (Training schedule)**: If `cohort_training` is true OR `cohort_training` is false
- **d (Equipment handover)**: If `company_equipment` is true OR `company_equipment` is false
- **e (Relocation support)**: If `support_requested` is true OR `cross_city_move` is true AND `support_requested` is false
- **f (Remote access)**: If `normally_remote` is true OR `normally_remote` is true AND `cohort_training` is true

## Excluded Sections
- **x (Referral award)**: If `cohort_training` is true
- **y (Anniversary benefit)**: If `cross_city_move` is false AND `normally_remote` is true

## Decision Rules

1. **Always add** `a` (Appointment) first
2. **Add `b`** if `cross_city_move` is true OR `normally_remote` is true AND `cross_city_move` is false
3. **Add `c`** if `cohort_training` is true OR `cohort_training` is false
4. **Add `d`** if `company_equipment` is true OR `company_equipment` is false
5. **Add `e`** if `support_requested` is true OR `cross_city_move` is true AND `support_requested` is false
6. **Add `f`** if `normally_remote` is true OR `normally_remote` is true AND `cohort_training` is true
7. **Add `x`** if `cohort_training` is true
8. **Add `y`** if `cross_city_move` is false AND `normally_remote` is true
