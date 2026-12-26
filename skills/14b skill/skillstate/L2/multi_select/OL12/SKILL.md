# Section Policy

- **a** — Include a, observed reward 1 for required section.

- **b** — Always skip. Include if support_requested=true. Include if cross_city_move=true. Include if company_equipment=true. Include if normally_remote=true. Include if cohort_training=true. Unresolved — The inclusion of 'Onboarding contact' (b) does not consistently correlate with any specific fact or combination of facts across all cases. While some cases show 'b' being rewarded (e.g., OL12-009), others indicate that 'b' was not required for task success (e.g., R01, R08, R17). The policy does not explicitly link 'b' to any of the five work order facts, and its presence in successful drafts appears to be coincidental rather than conditionally required.

- **c** — Include if cross_city_move is true. Skip if cross_city_move is false. When unresolved, Uncertainty in cases where cross_city_move is true but adding c was not required (e.g., R04). Unresolved — Conflicting evidence in case R04 where cross_city_move is true but adding c was not required despite bucket OL12-010 indicating it was rewarded

- **d** — Include if company_equipment is true. Skip if company_equipment is false. Unresolved. Unresolved — The inclusion of 'd' (Equipment handover) depends on 'company_equipment' being true, but there are conflicting cases where 'd' was added when 'company_equipment' was false and vice versa. The L1 skill notes that 'd' may not be required if 'company_equipment' is false, but some cases show 'd' being added and rewarded even when 'company_equipment' is false, suggesting uncertainty.

- **e** — Include if support_requested: false. Skip if support_requested: true.

- **f** — Include if cross_city_move and not normally_remote. Always skip.

- **x** — When support_requested is true, Include x, observed reward 1 for required section. When support_requested is false, Skip x, observed reward 0 for unneeded section.

- **y** — Include if support_requested is true and company_equipment is true. Skip if support_requested is false or company_equipment is false. Unresolved — Inconsistent outcomes for y when support_requested is true and company_equipment is false (e.g., R08 includes y with task_success true, while R02 includes y with task_success false). Unresolved — Inconsistent outcomes for y when support_requested is false and company_equipment is true (e.g., R20 includes y with task_success true, but no cases where y is excluded under these conditions).
