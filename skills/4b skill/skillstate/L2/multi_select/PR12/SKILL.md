# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'.

- **D** — Include if settlement_channel is 'platform'. Skip if settlement_channel is not 'platform'.

- **E** — Include if data_access is 'anonymous' or 'personal'. Skip if data_access is 'none'. Unresolved — Conflicting evidence in PR12-003 and PR12-009 about check E's applicability when data_access is 'none' or 'anonymous/personal'.

- **F** — Include if onsite_service is true and supplier_tier is premium. Skip if onsite_service is true and supplier_tier is not premium.
