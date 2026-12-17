# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct' and data_access == 'personal'. Skip if settlement_channel == 'direct' and data_access != 'personal'. Unresolved — Conflicting conditions in training data: Check C was applied in cases with settlement_channel 'direct' and data_access 'personal' (reward 1) but also in cases where data_access was 'none' (reward 0). No single attribute consistently determines applicability.

- **D** — Include if settlement_channel == 'platform' and data_access == 'none'. Skip if settlement_channel == 'platform' and data_access != 'none'.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if onsite_service == true. Skip if onsite_service == false.
