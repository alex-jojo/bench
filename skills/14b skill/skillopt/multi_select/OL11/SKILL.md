

**Mandatory Base Sections**
- `a` (Appointment): Always required
- `b` (Onboarding contact): Always required
- `c` (Training schedule): Required if `cohort_training` is true

**Conditional Sections**
- `d` (Equipment handover): Required if `company_equipment` is true (Patch 1) **OR** required if `company_equipment` is false (Patch 2/3) [Conflict: Support counts 4 vs 4]
- `e` (Relocation support): Required if `support_requested` is true (Patch 1/2) **OR** required if `cross_city_move` is false (Patch 3) [Conflict: Support counts 4 vs 2]
- `f` (Remote access): Required if `normally_remote` is true (Patch 1) **OR** required if `normally_remote` is false (Patch 3) [Conflict: Support counts 4 vs 2]

**Excluded Sections**
- `x` (Referral award): Never required (Patch 1/2) **OR** required if `cohort_training` is false (Patch 1) **OR** required if `support_requested` is true (Patch 2/3) [Conflict: Support counts 4 vs 4 vs 4]
- `y` (Anniversary benefit): Never required (Patch 1/2) **OR** required if `cohort_training` is false (Patch 2/3) [Conflict: Support counts 4 vs 4]

**Reward Rules**
- Adding `a`/`b` always gives +1 reward
- Other sections give +1 reward only if their condition is met (e.g., `c` requires `cohort_training`=true)
- Adding `x`/`y` gives 0 reward regardless of conditions
