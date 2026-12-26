

## Check Applicability Rules

| Check ID | Condition | Evidence Basis |
|----------|-----------|----------------|
| A | Always applicable | All trajectories (support_count=4) |
| B | Always applicable | All trajectories (support_count=4) |
| C | `settlement_channel` = direct **AND** `data_access` ≠ 'none' | R15 (direct+anonymous) applied, R05 (direct+none) did not (support_count=4) |
| D | `settlement_region` = overseas **AND** `settlement_channel` = platform | R12 (overseas+platform) applied, R02 (domestic+platform) did not (support_count=2) |
| E | `data_access` = personal | R16/R09 (personal) applied (support_count=4) |
| F | `onsite_service` = true **AND** `supplier_tier` = premium | R09/R06 (premium+onsite) applied, R18 (standard+onsite) did not (support_count=4) |

**Reward Interpretation**

- `reward == 1`: Check applies to application
- `reward == 0`: Check does not apply
- Uninspected checks must be evaluated if applicable

**Critical Error**

Omitting applicable checks (reward == 1) results in task failure.
