# Section Policy

- **a** — Include a (Appointment).

- **b** — Include b (Onboarding contact). Unresolved — Conflicting evidence in OL06-001 and OL06-009 suggests 'b' is universally required per policy but sometimes omitted in training outcomes. Case R02 (O2) shows 'b' not added when cross_city_move is true and support_requested is true, yet task_success is true. This contradicts the policy's universal requirement for 'b'.

- **c** — When cohort_training is true, Include c (Training schedule). When cohort_training is false, Skip c (Training schedule).

- **d** — When company_equipment is true, Include d (Equipment handover).

- **e** — When cross_city_move = true or normally_remote = true, Include e (Relocation support). When cross_city_move = false and normally_remote = false, Skip e (Relocation support).

- **f** — When normally_remote is true and company_equipment is true, Include f (Remote access). When normally_remote is false and company_equipment is true, Skip f (Remote access). Unresolved — Case R02: f added when normally_remote is false and company_equipment is false, conflicting with the rule.

- **x** — When cross_city_move is true and support_requested is false, Include x (Referral award). When cross_city_move is true and support_requested is true, Skip x (Referral award).

- **y** — When support_requested is true, Include y (Referral award). When support_requested is false, Skip y (Referral award). Unresolved — The inclusion of 'y' in cases where support_requested is false (e.g., case R02) contradicts the policy's fact-based selection. This suggests 'y' may have broader applicability than explicitly stated, but the evidence is inconclusive.
