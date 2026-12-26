

**Always Required Sections**
- `a` (Appointment) must be added in all cases.
- `b` (Onboarding contact) must be added in all cases.

**Conditional Required Sections**
- `c` (Training schedule) is required if `cohort_training` is true.
- `d` (Equipment handover) is required if `company_equipment` is true.
- `e` (Relocation support) is required if `support_requested` is true.
- `f` (Remote access) is required if `normally_remote` is true.

**Excluded Sections**
- `x` (Referral award) and `y` (Anniversary benefit) are never required and should not be added.

**Submission Rule**
- Submit only when the draft contains all required sections exactly once. Missing, duplicate, or irrelevant sections will fail the task.
