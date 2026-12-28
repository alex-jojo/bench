# Applicable Checks

- **A** — Include if settlement_region is domestic and settlement_channel is direct. Skip if settlement_region is overseas and settlement_channel is platform. Unresolved — The applicability of check A is not consistently determined by the five attributes. Training evidence shows conflicting cases where check A is included or skipped based on factors not directly tied to the five attributes. No clear, consistent rule can be derived from the provided data.

- **B** — Include if supplier_tier == 'premium' and data_access != 'none'. Include if supplier_tier == 'standard' and data_access == 'none'. Skip if supplier_tier == 'premium' and data_access == 'none'. Unresolved — Conflicting evidence in PR06-006 bucket indicates that the rule should include 'premium' and 'none' as valid cases, but case outcomes show reward 0 for such instances. This discrepancy requires further clarification.

- **C** — Include if settlement_channel is 'direct' or 'platform' and onsite_service is true. Skip if settlement_channel is 'direct' or 'platform' and onsite_service is false.

- **D** — Include if settlement_channel is 'platform'. Skip if settlement_channel is not 'platform'.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — When onsite_service is true, Include F: Onsite staff credentials. The check is required when onsite_service is true, as evidenced by consistent application in cases where onsite_service is true and data_access is personal. Findings depend on credential validity and employer verification, which are tied to onsite_service and data_access. When onsite_service is false, Skip F: Onsite staff credentials. The check is not required when onsite_service is false, as evidenced by cases where onsite_service is false and the check was not applied. Findings are not needed in this scenario. Unresolved — Conflicting evidence in PR06-004 and PR06-010 suggests uncertainty when data_access is not 'personal' and onsite_service is true. The policy requires resolving conflicts via training triples, but the case outcomes show inconsistent application of F in such scenarios.
