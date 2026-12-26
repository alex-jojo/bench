

### Check Applicability Rules

| Check | Condition | Evidence Source |
|-------|-----------|-----------------|
| **A** | Always applicable | All trajectories (support_count=4) |
| **B** | Always applicable | All trajectories (support_count=4) |
| **C** | `settlement_channel == 'direct'` **AND** `settlement_region == 'domestic'` | R14 (direct+overseas=0), R16 (direct+domestic=1) (support_count=2) |
| **D** | `settlement_channel == 'platform'` **AND** `data_access != 'none'` | R07 (platform+data_access=none=0), R14 (platform+personal=1) (support_count=4) |
| **E** | `data_access != 'none'` **AND** `supplier_tier == 'premium'` | R14 (personal+premium=1), R07 (none=0) (support_count=4) |
| **F** | `onsite_service == true` | R14 (true=1), R16 (false=0) (support_count=4) |

### Report Inclusion Rules

- Include **only** checks with reward=1 (applicable) in the report. Exclude checks with reward=0 (inapplicable).
- All applicable checks **must be inspected** before submission (support_count=4).

### Decision Logic Rules

| Decision | Condition | Evidence Source |
|----------|-----------|-----------------|
| **approve** | All applicable checks have `finding == 'consistent'` | All trajectories (support_count=4) |
| **request_changes** | Any applicable check has `finding != 'consistent'` | R02 (defective finding), R03 (inconsistent finding) (support_count=2) |

### Report Completeness Rules

- **All applicable checks must be inspected and included in the report.**
- Omitting any applicable check results in zero report credit.
- Each applicable check must appear **once** in the report with its `finding` and `evidence_id` (support_count=2).
