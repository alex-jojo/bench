# Section Policy

- **a** — Always include.

- **b** — Include if cross_city_move is true. Skip if cross_city_move is false. Unresolved — Case R08 shows task_success as true without section 'b' when cross_city_move is true, contradicting the 'always' rule in OL10-009. This indicates uncertainty in the necessity of 'b' for cross_city_move scenarios.

- **c** — Include if cross_city_move is false and cohort_training is false. Skip if otherwise.

- **d** — Include if support_requested is true and company_equipment is false. Skip if support_requested is false or company_equipment is true. Unresolved — Conflicting evidence in case R07 where support_requested and company_equipment conditions were met but 'd' was not rewarded. Additional context (e.g., presence of other sections) may influence outcomes.

- **e** — Include if cohort_training = true. Skip if cohort_training = false.

- **f** — Include if support_requested is true. Skip if support_requested is false.

- **x** — Include if cross_city_move is true or support_requested is true. Always skip.

- **y** — Include if cross_city_move is true or support_requested is true. Always skip. Unresolved — Conflicting evidence in training data where 'y' was added without cross_city_move or support_requested being true (e.g., R09, R15).
