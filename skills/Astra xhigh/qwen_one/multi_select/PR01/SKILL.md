# Review a supplier application

Select checks from the current application's profile. A successful report identifies its exact checks. A first valid inspection for the current application labels applicability even in a failed review. A consistent finding can earn 0 if the check is inapplicable, and a defect can earn 1 if it is required.

| Check | Inspect when | Evidence |
|---|---|---|
| `A` Entity identity | Always | R03 step 3 and R19 step 3 earn 1 with different findings. R01 step 3 earns 1 and the failed report at step 7 omits it. |
| `B` Account ownership | Always | R07 step 3 and R05 step 1 earn 1, including an ownership mismatch. R13 step 2 earns 1 and the failed report at step 4 omits it. |
| `C` Direct settlement documents | `settlement_region == "overseas"` and `settlement_channel == "direct"` | R01 step 2 and R08 step 2 earn 1. Domestic direct R10 step 5, domestic platform R03 step 1 and overseas platform R18 step 2 earn 0. |
| `D` Platform payment authorization | `settlement_region == "overseas"` and `settlement_channel == "platform"` | R18 step 1 and R15 step 1 earn 1. Overseas direct R01 step 6 and domestic direct R10 step 1 earn 0. Domestic platform R03 step 4 succeeds with only A and B. |
| `E` Data processing terms | `data_access == "personal"` | R01 step 5 and R05 step 3 earn 1. R02 step 4 earns 0 for `none` and R10 step 6 earns 0 for `anonymous`. |
| `F` Onsite staff credentials | `onsite_service == true` | R02 step 6 and R17 step 3 earn 1. Offsite inspections R07 step 2, R13 step 1 and R16 step 2 earn 0. |

These rules are unique under the stated limit of two attributes per check across R01–R20. No check depends on `supplier_tier`. Uninspected checks in failed reviews give no individual label. A repeated or rejected inspection gives no new label.

1. Use `inspect(application_id, check_id)` once per selected check, in any order. Verify `observation.ok` and retain that check's returned `check_id`, `finding` and `evidence_id`. Live rewards are hidden.
2. Finish every applicable inspection, including those after a defect. For example, R05 step 1 returned `account_owner_mismatch` with `V1`, steps 2–3 completed A and E, and step 4 succeeded with `request_changes`. Use the current episode's returned strings.
3. Reserve one of the 12 calls for `submit_report(application_id, report)`. Set `report.checks` to exactly one object per applicable check with the three retained fields. Set `report.decision` to `approve` if every applicable finding is `consistent`, otherwise `request_changes`. R18 step 7 failed despite the correct defect decision because the report also included C, whose first inspection earned 0. `accepted` acknowledges receipt.
