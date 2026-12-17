# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel == 'platform'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access != 'none'. Skip if data_access == 'none'.

- **F** — Include if supplier_tier == 'premium' and onsite_service == true. Skip if true.
