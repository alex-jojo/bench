# Section Policy

- **a** — Always include.

- **b** — Always include. Unresolved — Conflicting evidence between L1 skills and case outcomes suggests 'Onboarding contact' (b) may not always be required, but training data (case outcomes) show it is sometimes excluded despite policy claims.

- **c** — When cross_city_move and support_requested, Include c (Training schedule) when cross_city_move and support_requested are both true. Skip c (Training schedule) when cross_city_move and support_requested are not both true. Unresolved — Conflicting evidence in case R05 (cohort_training true, c not included) and case R16 (cross_city_move true, support_requested false, c included).

- **d** — When cross_city_move is true, Include d (Equipment handover). When cross_city_move is false, Skip d (Equipment handover). Unresolved — Conflicting cases where cross_city_move is true but 'd' is not included (e.g., case R02).

- **e** — When cross_city_move is true or support_requested is true, Include e (Relocation support). When cross_city_move is false and support_requested is false, Skip e (Relocation support).

- **f** — When cross_city_move is true and support_requested is false, Include f (Remote access). When cross_city_move is true and support_requested is true, Skip f (Remote access). Unresolved — Conflicting case outcomes where cross_city_move is true and support_requested is false but 'f' is not included (e.g., case R06).

- **x** — When support_requested is true, Include x (Referral award). When support_requested is false, Skip x (Referral award). Unresolved — Conflicting evidence in bucket OL11-006 suggests 'x' may apply when support_requested is false, but bucket OL11-014 explicitly ties 'x' to support_requested. The policy prioritizes bucket OL11-014's direct mapping to 'support_requested' as the governing condition.

- **y** — Include y (Anniversary benefit).
