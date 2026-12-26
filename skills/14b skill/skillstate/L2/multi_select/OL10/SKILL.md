# Section Policy

- **a** — Always include.

- **b** — Include if support_requested is true and normally_remote is false. Always skip.

- **c** — Always skip. Include if cohort_training is false. Unresolved — The inclusion of 'Training schedule' (c) appears inconsistent across cases. While some submissions with 'c' earned rewards (e.g., OL10-010), others with 'c' failed (e.g., R04). The evidence does not conclusively establish a reliable condition for 'c' based on the given facts.

- **d** — When company_equipment is false, Include d, observed reward 1 in cases where company_equipment is false (e.g., OL10-011). When company_equipment is true, Skip d, observed no reward in cases where company_equipment is true (e.g., OL10-003). When unresolved, Uncertainty remains for cases where company_equipment is true but d was included in successful drafts (e.g., R13). Unresolved — Conflicting evidence in cases where company_equipment is true but d was included in successful drafts (e.g., R13).

- **e** — Include if company_equipment is true and support_requested is false. Skip if company_equipment is true and support_requested is true. Skip if company_equipment is false. unresolved. Unresolved — The inclusion of 'e' (Relocation support) appears to depend on 'company_equipment' and 'support_requested', but conflicting case outcomes prevent a definitive rule. For example, 'e' was rewarded in cases where 'company_equipment' was true and 'support_requested' was false (OL10-012), but also in cases where 'support_requested' was true (OL10-004). Task success varied even with the same conditions, suggesting additional factors or incomplete policy data.

- **f** — When normally_remote is false, Include f, observed reward 1 (OL10-013). When normally_remote is true, Skip f, observed reward 0 (OL10-005).

- **x** — Include if cross_city_move is true or support_requested is true. Always skip.

- **y** — When cross_city_move is true, Include y, observed reward 1. When cross_city_move is false, Skip y, observed reward 0.
