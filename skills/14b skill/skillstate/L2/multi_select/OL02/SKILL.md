# Section Policy

- **a** — Always include. Skip if never.

- **b** — When cross_city_move is false, Include b, observed reward 1. When cross_city_move is true, Skip b, observed reward 0. Unresolved, conflicting evidence in cases like R03 where cross_city_move is false but b is not required. Unresolved — Conflicting evidence: cases where cross_city_move is false but b is not required (e.g., R03) and cases where cross_city_move is false and b is required (e.g., R04, R09)

- **c** — When cohort_training is true, Include 'c' when cohort_training is true, observed reward 1 in some cases, but conflicting outcomes exist. When cohort_training is false, Skip 'c' when cohort_training is false, but exceptions exist where 'c' was added without success. Unresolved due to conflicting case outcomes where 'c' was added with both success and failure regardless of cohort_training status. Unresolved — The inclusion of 'c' (Training schedule) is unresolved due to conflicting evidence where 'c' was added with both success and failure in cases with and without cohort_training true.

- **d** — Include if cohort_training is true. Skip if cohort_training is false.

- **e** — Include if support_requested is false. Skip if support_requested is true.

- **f** — When normally_remote: true, Include f (Remote access) with observed reward 1. When normally_remote: false, Skip f (Remote access) with observed reward 0.

- **x** — Always skip. Include if cross_city_move or support_requested. Include if cross_city_move and not support_requested. Include if not cross_city_move and support_requested. Skip if not cross_city_move and not support_requested. Unresolved — R1

- **y** — Always skip. Include if support_requested AND cross_city_move. Include if support_requested AND normally_remote. Include if company_equipment AND support_requested. Include if cohort_training AND support_requested. Include if cross_city_move AND normally_remote. Include if cross_city_move AND company_equipment. Include if normally_remote AND company_equipment. Include if cross_city_move AND normally_remote AND company_equipment. Unresolved — The evidence is insufficient to determine a clear condition for section 'y' (Anniversary benefit). There are conflicting examples where adding 'y' resulted in both 0 and 1 rewards, and no consistent pattern of attributes (support_requested, cross_city_move, normally_remote, company_equipment, cohort_training) reliably predicts its inclusion. The L1 skills indicate uncertainty, and the training data does not provide enough information to derive a definitive rule.
