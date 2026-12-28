# Section Policy

- **a** — Include a (Appointment).

- **b** — Include b (Onboarding contact). Unresolved — Conflicting evidence between policy (cross_city_move false) and case outcomes (b added when cross_city_move true).

- **c** — When cross_city_move is true, Include c (Training schedule). When cross_city_move is false, Skip c (Training schedule).

- **d** — Include d (Equipment handover). Unresolved — Conflicting evidence between OL07-003 (company_equipment → d) and OL07-011 (always include d) is resolved by case outcomes showing d is added even when company_equipment is false.

- **e** — When support_requested is true, Include e (Relocation support). When support_requested is true and cross_city_move is false, Include e (Relocation support). When support_requested is true and cross_city_move is true, Include e (Relocation support). Unresolved — Conflicting cases where support_requested is true but e is not added (e.g., case R06).

- **f** — When normally_remote is true, Include f (Remote access). When normally_remote is false, Skip f (Remote access).

- **x** — Always include. Unresolved — Conflicting evidence between bucket OL07-014 (always required) and case outcomes where 'x' is not included in final drafts (e.g., R07, R03). Case outcomes take precedence over L1 claims per instructions.

- **y** — Always skip.
