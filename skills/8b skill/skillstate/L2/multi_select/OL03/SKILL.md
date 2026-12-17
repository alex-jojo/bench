# Section Policy

- **a** — Always include.

- **b** — Always include.

- **c** — Include if cohort_training is false. Skip if cohort_training is true. Unresolved — Conflicting evidence in buckets OL03-002 and OL03-010 shows inconsistent rewards for adding 'c' (Training schedule). Some cases reward 'c' when support_requested and company_equipment are both true, while others show no clear pattern. Task success in case outcomes varies independently of 'c' inclusion, making it impossible to determine a definitive rule.

- **d** — Include if cross_city_move = true or support_requested = true. Always skip.

- **e** — Include if support_requested is false. Skip if support_requested is true.

- **f** — Include if cross_city_move is true or support_requested is true. Skip if cross_city_move is false and support_requested is false.

- **x** — Include if support_requested = true. Skip if support_requested = false.

- **y** — Always include.
