# Section Policy

- **a** — Always include.

- **b** — When cross_city_move is true or support_requested is true, Include b (Onboarding contact). When cross_city_move is false and support_requested is false, Skip b (Onboarding contact).

- **c** — When cross_city_move is false and cohort_training is false, Include c (Training schedule). When cross_city_move is true or cohort_training is true, Skip c (Training schedule).

- **d** — When company_equipment = false, Include d (Equipment handover). When company_equipment = true, Skip d (Equipment handover). Unresolved — Conflicting evidence in case_outcomes where company_equipment = true and 'd' is both included and excluded.

- **e** — When support_requested is true, Include e (Relocation support). When support_requested is false, Skip e (Relocation support). Unresolved — Conflicting evidence in OL03-004 and OL03-012 suggests 'e' may be added when support_requested is false, but policy enforcement is inconsistent.

- **f** — When cross_city_move is true or support_requested is true, Include f (Remote access). When cross_city_move is false and support_requested is false, Skip f (Remote access). Unresolved — Conflicting evidence in OL03-005 and OL03-013: 'f' is added universally in OL03-005 but only when cross_city_move or support_requested is true in OL03-013. This creates uncertainty when support_requested is false but cross_city_move is true (e.g., case R04).

- **x** — Always skip.

- **y** — When support_requested is true, Include y (Anniversary benefit). When support_requested is false, Skip y (Anniversary benefit). Unresolved — Conflicting evidence in cases where support_requested is true but 'y' is not included (e.g., case R07).
