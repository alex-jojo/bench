# Section Policy

- **a** — Always include.

- **b** — Include if support_requested is true. Skip if support_requested is false.

- **c** — Include if cohort_training is false and cross_city_move is true. Skip if otherwise. Unresolved — Conflicting evidence in cases where cross_city_move is true and cohort_training is false, but 'c' was added in some instances and not in others.

- **d** — Include if company_equipment is false. Skip if company_equipment is true.

- **e** — Include if cross_city_move is true or support_requested is true. Always skip.

- **f** — Include if normally_remote = false. Skip if normally_remote = true. Unresolved — Conflicting evidence in case R15 where 'f' was added despite normally_remote = true, suggesting potential additional dependencies not captured in the provided facts.

- **x** — Include if cross_city_move is true or support_requested is true. Always skip. Unresolved — Conflicting evidence: Some cases show 'x' is required when cross_city_move or support_requested is true, while others suggest it's not. The rule depends on these conditions, but there are exceptions where the task success was false even when 'x' was added.

- **y** — Include if cross_city_move is true. Include if support_requested is true. Unresolved — Conflicting evidence: 'y' was added in cases where cross_city_move is false (e.g., R02, R18) and support_requested is false, but task_success was true. This suggests 'y' may depend on other unobserved conditions.
