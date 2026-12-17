# Applicable Checks

- **A** — Include if material_handle_A_exists.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'. Unresolved — Conflicting conditions in PR10-001 (data_access) and PR10-007 (settlement_region) suggest uncertainty about whether settlement_region or data_access affect applicability. However, case outcomes show check C is used for both domestic and overseas settlements with direct channels.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if onsite_service is true. Skip if onsite_service is false.
