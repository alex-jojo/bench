

**Required Sections**
- a (Appointment) is always required.
- d (Equipment handover) is required if `cross_city_move` is true.
- e (Relocation support) is required if `support_requested` is true.
- c (Training schedule) is required if `cohort_training` is true.
- f (Remote access) is required if `normally_remote` is true.
- b (Onboarding contact) is required if `normally_remote` is false.
- x (Referral award) and y (Anniversary benefit) are never required.

**Validation Rules**
- Only sections a, b, c, d, e, f may be added (x/y are invalid).
- submit() succeeds only when all required sections are present exactly once.
- Adding any unrequired section (x/y) results in immediate rejection.
