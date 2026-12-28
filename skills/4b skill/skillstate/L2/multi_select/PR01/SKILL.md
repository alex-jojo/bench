# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access is 'none' or 'anonymous' and supplier_tier is 'premium'. Include if data_access is 'personal' and supplier_tier is 'premium' or 'standard'. Include if data_access is 'none' or 'anonymous' and supplier_tier is 'standard'. Unresolved — Conflicting conditions in PR01-003 and PR01-009 suggest ambiguity in data_access and supplier_tier interactions. Case outcomes (e.g., R03, R01) show Check E is included when data_access is 'anonymous' and supplier_tier is 'standard', contradicting PR01-003's 'premium' requirement.

- **F** — Include if onsite_service is true. Skip if onsite_service is false.
