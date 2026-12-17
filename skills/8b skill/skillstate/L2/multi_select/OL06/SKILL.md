# Section Policy

- **a** — Always include.

- **b** — Include if support_requested is true. Skip if support_requested is false. Unresolved — Conflicting evidence in case outcomes where 'b' was added and task_success was both achieved and not achieved under the same condition (support_requested = true).

- **c** — Include if cohort_training is true. Skip if cohort_training is false.

- **d** — Include if cross_city_move is true. Always skip.

- **e** — Include if cross_city_move = true and support_requested = false. Always skip.

- **f** — Always include.

- **x** — Include if support_requested is true or cross_city_move is true. Skip if support_requested is false and cross_city_move is false.

- **y** — Include if support_requested is true. Skip if support_requested is false. Unresolved — Conflicting evidence in case outcomes where 'y' was added with support_requested false but task_success was true (e.g., R02, R04, R05, R10, R11, R12). These cases suggest possible exceptions or unobserved factors, but the majority of successful cases align with the 'support_requested is true' rule.
