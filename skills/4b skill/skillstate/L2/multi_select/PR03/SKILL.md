# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel is 'direct' or 'platform' and settlement_region is 'domestic' or 'overseas'. Include if settlement_channel is 'direct' and (settlement_region is 'domestic' or 'overseas') and data_access is 'personal' or 'anonymous'. Unresolved — Case R01 shows conflicting outcomes for the same conditions, suggesting potential ambiguity in the rule.

- **D** — When settlement_channel is 'platform', Include Check D (Platform payment authorization) when settlement_channel is 'platform'. The rule holds in 4/5 cases where settlement_channel is 'direct' (inapplicable) and 1/1 case where 'platform' and 'personal' (applicable). However, a conflicting 'none' data_access case (reward 1 for defective inspection) suggests a policy inconsistency, but the fixed policy remains unmodified. When settlement_channel is not 'platform', Skip Check D (Platform payment authorization) when settlement_channel is not 'platform'. The reward for Check D in the 'direct' channel case (reward 0) confirms its dependency on settlement_channel. Unresolved — The 'none' data_access case for Check D remains unresolved due to insufficient evidence, but the fixed policy remains unmodified.

- **E** — Include if data_access == 'none' and supplier_tier == 'premium'. Skip if data_access != 'none' or supplier_tier != 'premium'. Unresolved — Conflicting evidence in PR03-003 and PR03-009 suggests check E's applicability depends on data_terms_missing, which is not directly tied to the five attributes. The policy may require additional conditions not captured by the provided attributes.

- **F** — Include if onsite_service is true. Skip if onsite_service is false. Unresolved — Case R02 shows check F was included when onsite_service is false, conflicting with the conditional rule.
