# Applicable Checks

- **A** — Always include.

- **B** — Include if entity_id_comparison.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'. Unresolved — Conflicting evidence in PR08-001 and PR08-007 suggests check C's applicability may depend on both settlement_channel and data_access, but the policy requires resolving conflicts by using training triples directly.

- **D** — When settlement_channel == 'platform', Include Check D (Platform payment authorization). The check is required only when the settlement_channel is 'platform', as direct payments do not necessitate platform authorization. This aligns with the policy that checks depend on at most two attributes, and in this case, the check depends solely on settlement_channel. When settlement_channel == 'direct', Skip Check D (Platform payment authorization). The check is not required when the settlement_channel is 'direct', as direct payments do not require platform authorization. This is confirmed by counterexamples in the training data.

- **E** — Include if data_access is 'personal' or 'anonymous' and supplier_tier is 'premium'. Skip if data_access is 'personal' or 'anonymous' and supplier_tier is 'standard'. Include if data_access is 'none' and supplier_tier is 'standard'. Unresolved — Conflicting evidence in PR08-003 and PR08-009 suggests ambiguity in conditions for E's applicability.

- **F** — Include if onsite_service is true and supplier_tier is premium. Skip if onsite_service is false or supplier_tier is not premium.
