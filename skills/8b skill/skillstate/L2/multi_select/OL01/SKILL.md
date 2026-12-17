# Section Policy

- **a** — Always include.

- **b** — Include if cross_city_move is false and cohort_training is true. Skip if otherwise.

- **c** — Include if cohort_training is true. Skip if cohort_training is false.

- **d** — Include if support_requested is true. Skip if support_requested is false.

- **e** — Include if normally_remote is true and company_equipment is true. Skip if otherwise.

- **f** — Include if support_requested is true or normally_remote is true. Always skip.

- **x** — Include if cross_city_move. Always skip. Unresolved — Conflicting evidence in bucket OL01-006 and OL01-014 about the necessity of 'x' when cross_city_move is false. Some cases show 'x' added with cross_city_move false but task failure, while others suggest it's only required when cross_city_move is true.

- **y** — Include if support_requested. Skip if not support_requested.
