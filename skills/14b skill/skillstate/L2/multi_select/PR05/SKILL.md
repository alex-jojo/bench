# Applicable Checks

- **A** — Always include.

- **B** — Include B: Account ownership. Applicable in all cases as per consistent first-use rewards across all pre-action states.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'. Unresolved — The skill in PR05-001 notes counterexamples where Check C was applied despite settlement_channel being 'direct', but no such cases are explicitly documented in the case_outcomes. This discrepancy suggests potential ambiguity in the policy for settlement_channel == 'direct'.

- **D** — When settlement_channel == 'platform', Include D, observed effect: check applies when settlement_channel is 'platform' (reward 1 in PR05-008, applicable in cases R05, R06, R07, R08, R16, etc.). When settlement_channel != 'platform', Skip D, observed effect: check does not apply when settlement_channel is 'direct' (reward 0 in PR05-002, not included in cases R02, R03, R04, R14).

- **E** — When data_access == 'personal', Include E: Data processing terms. When data_access != 'personal', Skip E: Data processing terms.

- **F** — When onsite_service is true, Include F, observed reward 1 for applicable checks in states S4-S12 (openings O4, O5, O6, O7, O8, O9, O10, O11, O12). When onsite_service is false, Skip F, observed reward 0 for inapplicable checks in states S1-S3 (openings O1, O2, O3).
