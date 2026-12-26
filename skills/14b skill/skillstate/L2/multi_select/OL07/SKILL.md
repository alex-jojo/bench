# Section Policy

- **a** — Always include.

- **b** — When cross_city_move is true, Include b, observed reward 1 in cases where cross_city_move is true (e.g., OL07-009, R05, R14, R17). When cross_city_move is false, Skip b, observed reward 0 in cases where cross_city_move is false (e.g., OL07-001, R01, R02). When unresolved, Uncertainty exists due to conflicting outcomes (e.g., R06 where cross_city_move is true but b was not added and task succeeded). Unresolved — Conflicting outcomes in cases where cross_city_move is true but b was not added and task succeeded (e.g., R06).

- **c** — When cohort_training is false, Include c, observed reward 1 (OL07-010). When cohort_training is true, Skip c, observed reward 0 (OL07-002).

- **d** — When company_equipment is true, Include d, observed reward 1 for valid first addition when company_equipment is true. When company_equipment is false, Skip d, observed reward 0 for unneeded section when company_equipment is false.

- **e** — When support_requested is true, Include e, observed reward 1 in cases where support_requested is true and other conditions are met (e.g., R02, R03, R04, R05, R12, R13, R20). When support_requested is false, Skip e, observed reward 0 in cases where support_requested is false and e was not added (e.g., R05, R06, R14, R17, R19). Include e only when support_requested is true, as per L1 skills and most training cases, despite some exceptions. Unresolved — Conflicting case outcomes where e was added when support_requested was false (R08, R15) and not added when support_requested was true (R06, R18).

- **f** — Include if normally_remote is true. Skip if normally_remote is false. Always skip.

- **x** — Include if support_requested: true or company_equipment: true. Skip if support_requested: false and company_equipment: false. When unresolved, Uncertainty in inclusion when support_requested and company_equipment are not both true or false. Unresolved — Conflicting evidence in OL07-006 where adding x with support_requested: true but company_equipment: false resulted in 0 reward, which contradicts the general rule

- **y** — Always skip. Include if support_requested and company_equipment is false. Include if cross_city_move and normally_remote. Unresolved — The evidence does not consistently support a conditional rule for section 'y'. It was added in some cases but not required for task success, and no clear pattern of inclusion based on the five attributes was identified.
