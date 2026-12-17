# Section Policy

- **a** — Always include.

- **b** — Include if cross_city_move is true. Skip if cross_city_move is false. Unresolved — Conflicting rewards for 'b' in cases with cross_city_move = true (e.g., R04 and R05). No clear additional condition resolves this discrepancy.

- **c** — Include if cross_city_move = true and cohort_training = false. Always skip.

- **d** — Include if company_equipment is true. Always skip.

- **e** — Include if support_requested = true and cross_city_move = false. Skip if support_requested = true and cross_city_move = true.

- **f** — Include if normally_remote is true and company_equipment is true. Always skip.

- **x** — Always include.

- **y** — Include if normally_remote is true. Always skip. Unresolved — Conflicting evidence: 'y' was added in cases where normally_remote was both true and false, with mixed task_success outcomes. No clear conditional pattern emerges across all training cases.
