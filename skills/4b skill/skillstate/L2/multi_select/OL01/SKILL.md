# Section Policy

- **a** — Include a (Appointment).

- **b** — When cross_city_move is false and support_requested is true, Include b (Onboarding contact). When cross_city_move is true or support_requested is false, Skip b (Onboarding contact).

- **c** — When cohort_training is true or normally_remote is true or support_requested is true, Include 'c' (Training schedule). When cohort_training is false and normally_remote is false and support_requested is false, Skip 'c' (Training schedule).

- **d** — When cross_city_move is true or support_requested is true, Include d (Equipment handover). When cross_city_move is false and support_requested is false, Skip d (Equipment handover).

- **e** — When support_requested is true, Include e (Relocation support). When support_requested is false, Skip e (Relocation support).

- **f** — When normally_remote is true or support_requested is true, Include f (Remote access) when either normally_remote or support_requested is true. This is based on the policy that 'f' is added if either condition is met, as evidenced by multiple training cases where 'f' was included when either fact was true. However, one counterexample exists where both conditions were true but 'f' was rejected, suggesting potential untested exceptions. Despite this, the majority of cases support this rule. When normally_remote is false and support_requested is false, Skip f (Remote access) when neither normally_remote nor support_requested is true. This is consistent with cases where 'f' was not added despite other conditions, as per the policy that 'f' is only required based on the two facts. Unresolved — Case R05 shows a scenario where support_requested is true but 'f' was added, yet the task_success was false. This may indicate an exception not covered by the rule, but the policy prioritizes recorded results over L1 claims.

- **x** — When support_requested is true, Include x (Referral award). When support_requested is false, Skip x (Referral award). Unresolved — Conflicting evidence in case R05 where support_requested is true but x was not added, suggesting policy inconsistencies. Unresolved — Case R02 and R03 show x is added when support_requested is true, but case R05 contradicts this, requiring further clarification.

- **y** — When support_requested is true or cross_city_move is true, Include y (Anniversary benefit). When support_requested is false and cross_city_move is false, Skip y (Anniversary benefit).
