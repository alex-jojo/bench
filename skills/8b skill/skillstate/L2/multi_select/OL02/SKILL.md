# Section Policy

- **a** — Always include.

- **b** — Always include. Unresolved — Conflicting evidence in case outcomes (e.g., R03) suggests uncertainty about the necessity of 'b' in all scenarios, though initial skills indicate it is consistently rewarded.

- **c** — Include if cohort_training is false. Skip if cohort_training is true.

- **d** — Include if company_equipment is false. Skip if company_equipment is true.

- **e** — Include if support_requested is true. Skip if support_requested is false.

- **f** — Include if cross_city_move is true. Always skip. Unresolved — Conflicting evidence: Bucket OL02-005 claims 'f' is always required, while OL02-013 indicates it depends on cross_city_move. Training cases show 'f' added in scenarios where cross_city_move is false (e.g., R03), but task success varies. No clear consensus on conditional dependencies beyond cross_city_move.

- **x** — Include if cross_city_move is true and support_requested is false. Include if cross_city_move is false and support_requested is true. Skip if otherwise. Unresolved — Conflicting evidence in OL02-006 and OL02-014 shows inconsistent reward outcomes for section x under overlapping conditions (e.g., cross_city_move false, support_requested true). No single rule can resolve all cases without ambiguity.

- **y** — Include if support_requested is true. Skip if support_requested is false. Unresolved — Conflicting evidence: 'y' was added in cases with support_requested = true (some succeeded, some failed), and 'y' is explicitly stated as never required in OL02-007. The policy may require 'y' only when support_requested is true, but task outcomes vary, indicating uncertainty.
