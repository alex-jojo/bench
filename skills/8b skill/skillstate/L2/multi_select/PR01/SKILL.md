# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_region == 'overseas' and settlement_channel == 'direct'. Skip if true.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel == 'direct'.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if onsite_service == true. Skip if onsite_service == false.
