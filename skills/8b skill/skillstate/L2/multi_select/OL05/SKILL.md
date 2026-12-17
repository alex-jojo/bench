# Section Policy

- **a** — Always include.

- **b** — Include if support_requested is true. Skip if support_requested is false. Unresolved — Conflicting evidence in case R07: support_requested is true, but 'b' was not included in the final draft. This contradicts the rule derived from OL05-009.

- **c** — Include if cohort_training is true. Skip if cohort_training is false.

- **d** — Include if company_equipment is true or support_requested is true. Always skip. Unresolved — The inclusion of 'd' (Equipment handover) appears inconsistent across cases. While the skill in bucket OL05-011 suggests it should be added when company_equipment is true or support_requested is true, bucket OL05-003 notes counterexamples where 'd' was added even when company_equipment is false. Additionally, case R09 shows 'd' was added despite neither company_equipment nor support_requested being true, indicating potential dependencies on other factors like cross_city_move. These contradictions suggest uncertainty in the rule.

- **e** — Include if support_requested = true. Include if cross_city_move = true and support_requested = false.

- **f** — Include if cross_city_move and support_requested. Include if normally_remote and company_equipment.

- **x** — Always include.

- **y** — Include if support_requested is true. Skip if support_requested is false. Unresolved — Conflicting evidence: Some cases where support_requested is true resulted in reward 0 (e.g., R02), while others with support_requested true had reward 1 (e.g., R07). No clear pattern resolves whether 'y' is always required when support_requested is true.
