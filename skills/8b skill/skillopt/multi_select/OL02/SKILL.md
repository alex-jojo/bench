

## Required Selection Rules

- **Always required**: `a` (Appointment), `x` (Referral award), `y` (Anniversary benefit)
- **Conditional requirements**:
  - `b` (Onboarding contact) if `support_requested` is true and `cross_city_move` is false
  - `c` (Training schedule) if `cohort_training` is false
  - `d` (Equipment handover) if `company_equipment` is false
  - `e` (Relocation support) if `support_requested` or `cross_city_move` is true
  - `f` (Remote access) if `normally_remote` is true or `company_equipment` is true

Dependencies:
- add_section('a') requires no prerequisites
- add_section('b') depends on `support_requested` and `cross_city_move`
- add_section('c') depends on `cohort_training` being false
- add_section('d') depends on `company_equipment` being false
- add_section('e') depends on `support_requested` or `cross_city_move`
- add_section('f') depends on `normally_remote` or `company_equipment`
