# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_region == 'overseas' and settlement_channel == 'direct'. Skip if settlement_region == 'domestic' or settlement_channel != 'direct'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if onsite_service is true. Skip if onsite_service is false. Unresolved — Conflicting evidence in PR02-004 and PR02-010 shows inconsistent reward patterns for check F when onsite_service is true. Some cases with identical conditions received reward 1 or 0, indicating potential dependence on unaccounted factors. The policy constraints limit checks to at most two attributes, but the observed dependency on onsite_service introduces uncertainty.
