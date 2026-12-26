

### Section Inclusion Rules

- **a (Appointment)**: Always required.
- **b (Onboarding contact)**: Required if `cross_city_move` is true.
- **c (Training schedule)**: Required if `cohort_training` is false.
- **d (Equipment handover)**: Always required regardless of other facts.
- **e (Relocation support)**: Required if `cross_city_move` is true or `support_requested` is true.
- **f (Remote access)**: Required if `company_equipment` is true and `normally_remote` is false.
- **x (Referral award)**: Required if `support_requested` is true and `cross_city_move` is false.
- **y (Anniversary benefit)**: Required if `normally_remote` is true and `company_equipment` is false.
