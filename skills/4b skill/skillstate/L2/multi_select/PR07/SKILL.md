# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access is personal or anonymous. Skip if data_access is none.

- **F** — Always include. Unresolved — Conflicting evidence in buckets PR07-004 and PR07-010 about check F's applicability when onsite_service is false. Training cases show check F is sometimes included when onsite_service is false, contradicting the 'always required' claim in PR07-004.
