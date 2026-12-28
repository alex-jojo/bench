# Section Policy

- **a** — Always include.

- **b** — When cross_city_move is true and company_equipment is true, Include b (Onboarding contact). When cross_city_move is false or company_equipment is false, Skip b (Onboarding contact). Unresolved — Conflicting evidence in OL10-001 and OL10-009 suggests 'b' may not always be required when cross_city_move and company_equipment are true, but the skill in OL10-001 explicitly states this condition. Case outcomes show inconsistency, but the policy must be derived from training triples.

- **c** — When support_requested is true and normally_remote is true, Include c (Training schedule). When support_requested is false or normally_remote is false, Skip c (Training schedule).

- **d** — When cross_city_move is true or company_equipment is true, Include d (Equipment handover). When cross_city_move is false and company_equipment is false, Skip d (Equipment handover).

- **e** — When cross_city_move is true or support_requested is true, Include e (Relocation support). When cross_city_move is false and support_requested is false, Skip e (Relocation support). Unresolved — Case R06 shows 'e' added when cross_city_move is false, support_requested is false, and company_equipment is true, which conflicts with the derived rule.

- **f** — When support_requested is true, Include f (Remote access). When support_requested is false, Skip f (Remote access).

- **x** — Include x (Referral award).

- **y** — When cross_city_move and support_requested, Include y (Anniversary benefit). When not (cross_city_move or support_requested), Skip y (Anniversary benefit). Unresolved — Conflicting evidence in OL10-015 and OL10-007 suggests 'y' is added in cases where cross_city_move is true and support_requested is false (e.g., O4), or when support_requested is true and cross_city_move is false (e.g., O9), but the policy must be derived from the training evidence.
