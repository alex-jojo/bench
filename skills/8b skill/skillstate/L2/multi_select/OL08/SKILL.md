# Section Policy

- **a** — Always include.

- **b** — Include if cross_city_move is true and support_requested is false. Always skip.

- **c** — Include if cross_city_move is true. Always skip. Unresolved — Conflicting evidence in bucket OL08-010 shows 'c' was rewarded in cases where cross_city_move = true but also un-rewarded in similar scenarios, indicating uncertainty about the policy's consistency.

- **d** — Include if cross_city_move is true or support_requested is true. Always skip.

- **e** — Include if support_requested = true. Skip if support_requested = false. Unresolved — Conflicting evidence: 'e' is added when support_requested = false in some cases (e.g., R06) despite the rule stating it should only be added when support_requested = true. No clear secondary condition (e.g., cross_city_move) consistently explains these exceptions.

- **f** — Include if normally_remote is false. Skip if normally_remote is true. Unresolved — Conflicting evidence in bucket OL08-005 shows 'f' was rewarded when normally_remote was false (on-site) and in bucket OL08-013, 'f' is tied to on-site work. However, case R18 shows 'f' added when normally_remote was true (remote), contradicting the pattern. No clear policy resolves this ambiguity.

- **x** — Include if support_requested is true or company_equipment is true. Skip if support_requested is false and company_equipment is false. Unresolved — Conflicting outcomes in case outcomes where 'x' was added with support_requested or company_equipment true but not rewarded (e.g., R03, R14, R20).

- **y** — Include if cross_city_move is true or support_requested is true. Always skip.
