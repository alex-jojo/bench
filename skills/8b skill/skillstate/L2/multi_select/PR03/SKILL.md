# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel == 'platform'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel == 'direct'.

- **E** — Include if data_access is 'personal' or 'anonymous'. Skip if data_access is 'none'.

- **F** — Include if onsite_service == true. Skip if onsite_service == false.
