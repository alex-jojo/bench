# Section Policy

- **a** — Include a (Appointment).

- **b** — When support_requested = true, Include b (Onboarding contact). When support_requested = false, Skip b (Onboarding contact).

- **c** — When cohort_training is false, Include c (Training schedule). When cohort_training is true, Skip c (Training schedule). Unresolved — Conflicting evidence in bucket OL09-002 and OL09-010 about 'c' inclusion when cohort_training is true (case R04).

- **d** — When company_equipment is true or cross_city_move is true, Include d (Equipment handover). When company_equipment is false and cross_city_move is false, Skip d (Equipment handover). Unresolved — The counterexample in OL09-003 shows 'd' was added when both company_equipment and cross_city_move were false, conflicting with the policy. However, the skill in OL09-011 states 'd' is added when company_equipment is false, which may be an error. The correct rule must align with the policy and case outcomes, leading to a conditional rule based on the two facts.

- **e** — When support_requested is true or cross_city_move is true, Include e (Relocation support). When support_requested is false and cross_city_move is false, Skip e (Relocation support).

- **f** — When support_requested = true and cross_city_move = false and normally_remote = false, Include f (Remote access). When support_requested = true and cross_city_move = false and normally_remote = true, Skip f (Remote access).

- **x** — Include x (Referral award).

- **y** — Include y (Anniversary benefit).
