# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel == 'direct'.

- **E** — Include if data_access != 'none'. Skip if data_access == 'none'.

- **F** — Include if supplier_tier == 'premium' and onsite_service == true. Skip if true. Unresolved — The applicability of Check F may depend on additional attributes not explicitly captured in the training data, but based on the provided evidence, the primary condition is supplier_tier == 'premium' and onsite_service == true.
