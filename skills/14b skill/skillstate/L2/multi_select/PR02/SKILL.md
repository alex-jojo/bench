# Applicable Checks

- **A** — Include A, finding depends on name match.

- **B** — Include B: Account ownership, applicable in all cases.

- **C** — Include if settlement_channel = 'direct' AND settlement_region = 'overseas'. Skip if settlement_channel ≠ 'direct' OR settlement_region ≠ 'overseas'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — When data_access == 'personal', Include E, observed effect: applicable (reward 1). When data_access != 'personal', Skip E, observed effect: inapplicable (reward 0).

- **F** — When onsite_service is true, Include F, observed outcome: check F is required and must be inspected for onsite staff credentials. When onsite_service is false, Skip F, observed outcome: check F is not required and does not need to be inspected.
