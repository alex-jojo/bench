

## Required Section Rules

- **Always add** `a` (Appointment)
- **Add** `c` (Training schedule) if `cohort_training` is true
- **Add** `d` (Equipment handover) if `company_equipment` is true
- **Add** `e` (Relocation support) if `cross_city_move` is true
- **Add** `f` (Remote access) if `normally_remote` is true

## Conditional Sections
- **Add** `x` (Referral award) if `cross_city_move` and `support_requested` are inverse
- **Add** `y` (Anniversary benefit) if `support_requested` is false

## Excluded Sections
- `b` (Onboarding contact) is never required

a

y

x
