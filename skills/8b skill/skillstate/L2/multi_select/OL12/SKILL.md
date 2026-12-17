# Section Policy

- **a** — Always include.

- **b** — Always include. Unresolved — Conflicting claims between bucket OL12-001 (always required) and case outcomes where 'b' is not added yet task_success is true. Training data shows 'b' is sometimes omitted in successful submissions, contradicting the 'always' claim.

- **c** — Include if cohort_training is true. Skip if cohort_training is false.

- **d** — Include if company_equipment is false. Skip if company_equipment is true.

- **e** — Include if cross_city_move is true. Skip if cross_city_move is false.

- **f** — Include if cross_city_move is true and support_requested is false. Always skip.

- **x** — Include if support_requested is true. Skip if support_requested is false.

- **y** — When support_requested = true or cross_city_move = true, Include y, observed effect: reward 1 in 10/13 cases where either condition is true. When support_requested = false and cross_city_move = false, Skip y, observed effect: reward 0 in 3/13 cases where both conditions are false.
