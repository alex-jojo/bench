# Section Policy

- **a** — Include 'a' (Appointment).

- **b** — When cross_city_move = true and support_requested = false, Include b (Onboarding contact). When cross_city_move = false or support_requested = true, Skip b (Onboarding contact).

- **c** — When cross_city_move is true, Include c (Training schedule). When cross_city_move is false, Skip c (Training schedule).

- **d** — Include d (Equipment handover). Unresolved — The rule for 'd' (Equipment handover) appears to be consistently added in most cases, but there are exceptions (e.g., case R06 where company_equipment is true but 'd' is not included). This suggests a potential conflict between the skill description and the case outcomes. However, the case outcomes are considered authoritative, indicating that 'd' is always added regardless of company_equipment.

- **e** — When cross_city_move is true, Include e (Relocation support). When support_requested is true and cross_city_move is false, Include e (Relocation support). Unresolved — Case R06 shows 'e' added when cross_city_move is false and support_requested is false, conflicting with the derived rule.

- **f** — When cross_city_move is true, Include f (Remote access) when cross_city_move is true, as evidenced by multiple cases where this condition holds. The policy consistently applies 'f' in such scenarios. When cross_city_move is false and normally_remote is false, Include f (Remote access) when cross_city_move is false but normally_remote is false, as seen in cases where this combination occurs. This aligns with the observed inclusion of 'f' in such scenarios. Unresolved — Conflicting evidence between OL08-005 and OL08-013 suggests 'f' may depend on both cross_city_move and normally_remote, but the exact combination remains ambiguous in some cases.

- **x** — Include x (Referral award). Unresolved — Conflicting evidence between bucket OL08-014 (claiming x is conditional on cross_city_move or support_requested) and case outcomes (showing x is added in all scenarios, including when both are false).

- **y** — Always include. Unresolved — The rule for 'y' (Referral award) is conflicting between the 'support_requested' condition and the consistent inclusion in all successful submissions. The evidence shows 'y' is added in cases where 'support_requested' is false, but the policy states that options may not align with their names. The correct rule is that 'y' is always required, but the conflicting evidence suggests exceptions not tied to 'support_requested'.
