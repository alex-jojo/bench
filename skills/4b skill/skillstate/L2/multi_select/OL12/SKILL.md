# Section Policy

- **a** — Always include.

- **b** — When cross_city_move is true, Include 'b' (Onboarding contact). When cross_city_move is false, Skip 'b' (Onboarding contact).

- **c** — Include c (Training schedule). Unresolved — Conflicting evidence between skill claims and case outcomes for 'c' (Training schedule). Case R01 shows 'c' is not included when cohort_training is false, contradicting the skill's assertion that 'c' is always included. However, case R14 shows 'c' is included when cohort_training is false, aligning with the skill in OL12-010. The policy is inconsistent due to conflicting training evidence.

- **d** — Always include. Unresolved — Conflicting evidence between skill claims and case outcomes for 'd' (Equipment handover). The skill asserts it is always required, but case R01 shows it was not added when company_equipment was true and normally_remote was true.

- **e** — When cross_city_move: true or support_requested: true, Include e (Relocation support). When cross_city_move: false and support_requested: false, Skip e (Relocation support). Unresolved — Case R10 shows 'e' is added when cross_city_move: false and support_requested: false, conflicting with the rule above.

- **f** — When cross_city_move = true and normally_remote = false, Include f (Remote access). Skip f (Remote access). Unresolved — Conflicting evidence in case R07 where 'f' is added despite cross_city_move = false and normally_remote = false.

- **x** — When support_requested is true, Include x (Referral award). When support_requested is false, Skip x (Referral award).

- **y** — Skip y (Anniversary benefit). Unresolved — Conflicting claims between OL12-007 (y is not required) and OL12-015 (y is required in all valid cases) require resolution based on case outcomes. Case outcomes show 'y' is sometimes included and sometimes not, suggesting it is not always required. However, OL12-015's policy claim conflicts with this evidence.
