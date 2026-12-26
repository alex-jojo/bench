# Section Policy

- **a** — Include a with reward 1.

- **b** — Include if cross_city_move is true. Skip if cross_city_move is false. Unresolved — Conflicting evidence exists for cases where cross_city_move is true but b was not included in successful drafts (e.g., R06). This suggests the rule may not fully capture all conditions.

- **c** — When cohort_training: true, Include c, reward 1. When cohort_training: false, Skip c, reward 0. Unresolved. Unresolved — The inclusion of 'c' (Training schedule) appears to conflict with observed outcomes where it was added when cohort_training was false (e.g., R03) and omitted when cohort_training was false (e.g., R06), suggesting no strict dependency on cohort_training.

- **d** — Include if company_equipment is true. Skip if company_equipment is false.

- **e** — Include if cross_city_move = true. Skip if cross_city_move = false.

- **f** — Always include. Skip if support_requested && normally_remote.

- **x** — When unresolved, Uncertain whether to include x. Unresolved — The training evidence shows conflicting outcomes for adding section x: it was rewarded in all cases in bucket OL04-014 but not rewarded in bucket OL04-006. This indicates uncertainty about whether x is universally required or conditionally required based on specific attributes. The evidence does not provide sufficient information to determine a consistent rule for x.

- **y** — Skip y because adding it does not consistently yield a reward and task success varies across cases. When support_requested is true and cross_city_move is true, Include y as it was added in some cases where both conditions were met and resulted in task success. When cohort_training is true, Include y as it was present in drafts where training was required. When normally_remote is true, Include y as it appeared in drafts for remote workers. When company_equipment is false, Include y as it was added when equipment wasn't issued. Unresolved — The inclusion of y appears conditional but no consistent pattern emerges from the data; multiple factors may apply without clear priority.
