# Section Policy

- **a** — Always include. Skip if never.

- **b** — Always include. Include if support_requested is true. Skip if support_requested is false. Include if cross_city_move is true. Include if normally_remote is true. Include if company_equipment is false. Include if cohort_training is false. Skip if cohort_training is true. Unresolved — R05 Unresolved — R14 Unresolved — R20

- **c** — When cohort_training = false, Include c (Training schedule) with reward 1. When cohort_training = true, Skip c (Training schedule) with reward 0.

- **d** — When company_equipment is false, Include d, observed reward 1. When company_equipment is true, Skip d, observed reward 0.

- **e** — Include if support_requested is true. Skip if support_requested is false.

- **f** — When cross_city_move is true and support_requested is false, Include f, observed reward 1. Skip f, observed reward 0.

- **x** — Include if support_requested is true. Skip if support_requested is false.

- **y** — When support_requested = true, Include y, observed reward 1 in some cases, 0 in others. Unresolved due to conflicting outcomes. When support_requested = false, Skip y, no observed effect. Unresolved due to conflicting outcomes. Unresolved — R1
