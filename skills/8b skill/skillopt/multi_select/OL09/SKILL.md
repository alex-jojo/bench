

## Policy Rules

### Mandatory
- **a** (Appointment) - Always required
- **b** (Onboarding contact) - Always required

### Conditional
- **c** (Training schedule) - If `cohort_training = true`
- **d** (Equipment handover) - If `company_equipment = true`
- **e** (Relocation support) - If `support_requested = true OR cross_city_move = true`
- **f** (Remote access) - If `normally_remote = true`

### Excluded
- **x** (Referral award) - Never required
- **y** (Anniversary benefit) - Never required
