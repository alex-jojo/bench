

Mandatory Sections:
- 'a' (Appointment) always required
- 'b' (Onboarding contact) always required
- 'y' (Anniversary benefit) always required

Conditional Sections:
| Section | Condition |
|--------|---------|
| 'c' (Training schedule) | cohort_training=false AND company_equipment=true |
| 'd' (Equipment handover) | company_equipment=false |
| 'e' (Relocation support) | support_requested=true OR cross_city_move=true OR (company_equipment=true AND normally_remote=true) |
| 'f' (Remote access) | normally_remote=true |
| 'x' (Referral award) | normally_remote=false

Excluded Sections:
- 'x' (Referral award) never required (conflict resolved: success's conditional rule overrides failure's exclusion)

Reward Rules:
- Adding 'a'/'b'/'y' always gives +1 reward
- Adding conditional sections gives +1 reward only if corresponding fact is true
