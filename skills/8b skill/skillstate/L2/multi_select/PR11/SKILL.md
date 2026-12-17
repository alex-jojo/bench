# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'. Unresolved — Conflicting examples where settlement_channel == 'direct' but reward 0 was assigned (e.g., T05, R06) despite other attributes like data_access or onsite_service varying. The exact conditions remain uncertain due to potential interactions with other attributes not fully specified in the policy.

- **D** — Include if settlement_channel == 'platform' and data_access == 'anonymous'. Skip if settlement_channel == 'direct' or data_access == 'none'.

- **E** — Include if data_access is 'anonymous' or 'personal'. Skip if data_access is 'none'.

- **F** — Include if onsite_service == true. Skip if onsite_service == false.
