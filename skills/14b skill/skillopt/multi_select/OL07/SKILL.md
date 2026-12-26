

### Required Section Rules

- **a (Appointment)** is always required.
- **b (Onboarding contact)** is required if `cross_city_move` is true.
- **c (Training schedule)** is required if `cohort_training` is true.
- **d (Equipment handover)** is required if `company_equipment` is true.
- **f (Remote access)** is required if `normally_remote` is true.

### Forbidden Sections

- **e (Relocation support)**, **x (Referral award)**, and **y (Anniversary benefit)** are never required.

**Dependencies**
- `add_section('b')` requires `cross_city_move` = true.
- `add_section('c')` requires `cohort_training` = true.
- `add_section('d')` requires `company_equipment` = true.
- `add_section('f')` requires `normally_remote` = true.

**Selection Constraints**
- Only sections 'a', 'b', 'c', 'd', 'f' can be required based on facts.
- Sections 'e', 'x', 'y' are excluded by policy and must never be added.

**State Transitions**
- Adding 'a' always appends to draft with reward 1.
- Adding 'b' appends only if `cross_city_move` is true (reward 1 if correct, 0 otherwise).
- Adding 'c' appends only if `cohort_training` is true (reward 1 if correct, 0 otherwise).
- Adding 'd' appends only if `company_equipment` is true (reward 1 if correct, 0 otherwise).
- Adding 'f' appends only if `normally_remote` is true (reward 1 if correct, 0 otherwise).
- Adding 'e', 'x', 'y' results in reward 0 and unchanged draft.
