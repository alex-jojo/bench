

## Check Applicability Rules
| Check ID | Applicable When | Evidence |
|----------|------------------|--------|
| A | Always | Reward=1 in all trajectories (both groups) |
| B | Always | No explicit restrictions (both groups) |
| C | settlement_channel=direct AND data_access != none | Successful group's attribute-based rule (contradicts failed group's "not restricted" but aligns with policy) |
| D | settlement_channel=platform AND onsite_service=true | Both groups agree (failed: R13, successful: explicit rule) |
| E | data_access != none | Successful group's attribute-based rule (overrides failed group's "always applicable" due to policy alignment) |
| F | onsite_service=true AND supplier_tier=premium | Successful group's attribute-based rule (overrides failed group's "onsite_service=true only" due to policy alignment) |

## Report Composition Rules
1. **Inclusion**: Only include checks with reward=1 from first inspection (failed group: trajectories R09/R05 excluded F when reward=0)
2. **Completeness**: Inspect all checks before submission (failed group: trajectory 1 failed for omitting checks A, C, E despite reward=1)
3. **Decision Logic**: Use 'request_changes' if any applicable check (reward=1) has defective finding (successful group: decision=approve only if all findings are consistent)
4. **Applicability Determination**: First inspection's reward value determines inclusion/exclusion (both groups: all trajectories used reward values)
