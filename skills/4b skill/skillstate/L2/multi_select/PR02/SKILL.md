# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Always include.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if onsite_service == 'true'. Skip if onsite_service == 'false'. Unresolved — Conflicting evidence in PR02-010 suggests check F may be conditionally required based on supplier_tier when onsite_service is true, but this is not consistently validated across all cases.
