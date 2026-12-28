# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct' and settlement_region == 'domestic'. Skip if settlement_channel != 'direct' or settlement_region != 'domestic'. Unresolved — Conflicting evidence in PR09-007 and PR09-001 about check C's universality, but PR09-007's condition aligns with case R09 where check C was included.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'. Unresolved — PR09-003 suggests E is consistently applicable across all scenarios, but this conflicts with PR09-009's data_access-specific condition. The policy remains fixed, but untested scenarios (e.g., data_access variations not fully validated) leave some uncertainty.

- **F** — Include if onsite_service is true. Skip if onsite_service is false.
