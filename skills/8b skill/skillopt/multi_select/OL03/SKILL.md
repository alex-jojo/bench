

## Required Section Rules

### Always add:
- `a` (Appointment)
- `y` (Anniversary benefit)

### Conditional additions:
- If `cross_city_move` is true → add `b` (Onboarding contact)
- If `cross_city_move` or `support_requested` is true → add `e` (Relocation support)
- If `company_equipment` is false → add `d` (Equipment handover)
- If `company_equipment` is true and `normally_remote` is false → add `f` (Remote access)
- If `normally_remote` is false → add `x` (Referral award)

### Exclusions:
- No sections are excluded

## Selection Constraints
- `a` and `y` are always required
- `b` is required only when `cross_city_move` is true
- `e` is required when `cross_city_move` or `support_requested` is true
- `d` is required when `company_equipment` is false
- `f` is required when `company_equipment` is true and `normally_remote` is false
- `x` is required when `normally_remote` is false
