# Section Policy

- **a** — Include a (Appointment) as it is universally required in all successful cases and appears in every pre-action state. When never, Skip a (Appointment) if not required, but no evidence supports this. When unresolved, Uncertainty remains if any case excluded a (Appointment), but all case_outcomes include it.

- **b** — When cross_city_move is true, Include b, observed reward 1. When cross_city_move is false, Skip b, observed reward 0.

- **c** — When cohort_training = false, Include c, observed reward 1. When cohort_training = true, Skip c, observed reward 0.

- **d** — Include if company_equipment is true. Skip if company_equipment is false. Unresolved — OL03-003 Unresolved — OL03-011

- **e** — Always include.

- **f** — When normally_remote is false, Include f, observed reward 1. When normally_remote is true, Skip f, observed reward 0.

- **x** — When support_requested is true, Include x, observed reward 1 in cases where support_requested is true and task_success is true (e.g., R04, R15, R18). When support_requested is false, Skip x, observed reward 0 in cases where support_requested is false (e.g., R08, R11, R16).

- **y** — When support_requested is true, Include y, observed reward 1 in cases R04, R15, R18, R19 (e.g., O1, O5, O12, O18). When support_requested is false, Skip y, observed reward 0 in cases R01, R09, R10, R13, R16, R17, R19 (e.g., O3, O9, O10, O12, O16, O17, O19). When unresolved, Uncertain whether to include y when support_requested is false, as some cases with support_requested false include y (e.g., R01, R09, R10, R13, R16, R17, R19) while others do not (e.g., R16). Unresolved — The inclusion of y when support_requested is false is inconsistent across cases, making it difficult to determine a definitive condition.
