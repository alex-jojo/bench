

**Mandatory Sections**
- `a` (Appointment) is always required.
- `b` (Onboarding contact) is always required.
- `x` (Referral award) is always required.

**Conditional Sections**
- `c` (Training schedule) is required if `cohort_training` is true.
- `d` (Equipment handover) is required if `company_equipment` is true.
- `e` (Relocation support) is required if `support_requested` is true.
- `y` (Anniversary benefit) is required if `support_requested` is true AND (`cross_city_move` is true OR `cohort_training` is true).
- `f` (Remote access) is required if `normally_remote` is true.
- `x` (Referral award) is always required (explicitly retained despite conditional claims).

**Submission Rules**
- Draft must contain exactly one instance of each required ID (a, b, x, and any applicable conditionals). Duplicates or omissions fail the task.

**Error Analysis**
- Conflicts resolved: 'b' and 'x' are both mandatory due to explicit evidence. Conditional rules for 'y' and 'f' merged based on overlapping fact dependencies. 'b' remains always required despite success group's conditional claims.
