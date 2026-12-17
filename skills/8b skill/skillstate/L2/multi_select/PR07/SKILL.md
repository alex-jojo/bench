# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel == 'platform' and data_access == 'anonymous'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access == 'personal' or data_access == 'anonymous'. Skip if data_access == 'none'.

- **F** — Include if onsite_service: true. Skip if onsite_service: false.
