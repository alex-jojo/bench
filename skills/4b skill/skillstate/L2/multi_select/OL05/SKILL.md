# Section Policy

- **a** — Always include.

- **b** — When support_requested is true, Include b (Onboarding contact). When support_requested is false, Skip b (Onboarding contact).

- **c** — Include c (Training schedule).

- **d** — Include d (Equipment handover). Unresolved — Case R08 contradicts the 'always' rule for 'd' (cross_city_move: false, company_equipment: true, but 'd' not included).

- **e** — When cross_city_move is true or support_requested is true, Include e (Relocation support). When cross_city_move is false and support_requested is false, Skip e (Relocation support).

- **f** — When normally_remote is true, Include f (Remote access). When normally_remote is false, Skip f (Remote access). Unresolved — Conflicting evidence between OL05-005 and OL05-013: 'f' is required when both 'normally_remote' and 'company_equipment' are true (OL05-005), but also when 'normally_remote' is true or 'support_requested' is true (OL05-013). The observed results in case outcomes (e.g., R10, R15) show 'f' is added when 'normally_remote' is true regardless of 'company_equipment', suggesting OL05-005 is incorrect. However, the policy states section names do not inherently indicate requirement, so the correct rule must align with the training evidence.

- **x** — Always include.

- **y** — Include y (Anniversary benefit). Unresolved — Conflicting claims about 'y' (Anniversary benefit) being always required vs. never required. Case outcomes show inconsistent inclusion in successful submissions, but policy derivation prioritizes the skill in OL05-015 which states 'y' is always required.
