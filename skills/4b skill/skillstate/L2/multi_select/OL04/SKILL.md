# Section Policy

- **a** — Always include.

- **b** — When cross_city_move is true, Include 'b' (Onboarding contact) when cross_city_move is true. When cross_city_move is false, Skip 'b' (Onboarding contact) when cross_city_move is false.

- **c** — When cohort_training is true, Include c (Training schedule). When cohort_training is false, Skip c (Training schedule).

- **d** — When company_equipment: true, Include d (Equipment handover). When company_equipment: false, Skip d (Equipment handover).

- **e** — When support_requested is false, Include e (Relocation support). When support_requested is true, Skip e (Relocation support).

- **f** — When normally_remote is true, Include f (Remote access) when normally_remote is true. When company_equipment is true and normally_remote is false, Include f (Remote access) when company_equipment is true and normally_remote is false. Unresolved — Conflicting conditions between OL04-005 and OL04-013 require further validation.

- **x** — Include if support_requested is true. Skip if support_requested is false. Unresolved — The inclusion of x (Referral award) is inconsistent across cases. While it is added in scenarios where support_requested is true (e.g., O1, O2, O3, O5, O6, O10, O12, O13, O14, O15, O16), it is also added in cases where support_requested is false (e.g., O6). This contradiction means the rule cannot be determined with certainty based on the provided training evidence.

- **y** — Always include. Unresolved — The rule for 'y' (Anniversary benefit) is conflicting between buckets OL04-007 and OL04-015. While OL04-015 claims 'y' is consistently added across all cases, OL04-007 shows 'y' is added in 2 cases with support_requested true and 6 with false. This inconsistency suggests 'y' may be always required but influenced by unobserved factors.
