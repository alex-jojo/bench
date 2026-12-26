

## Check Applicability
Evaluate each check's conditions against the application's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). A check is applicable if it matches at least one of the Boolean functions defined in the policy.

## Mandatory Inspection
Inspect all applicable checks before submitting. If any check's reward is 0, it is not applicable and should be skipped. Complete all applicable checks regardless of intermediate rewards.

## Report Completeness
Ensure all applicable checks are included in the report, even if defective findings are discovered. Include every inspected check with its finding and evidence ID, regardless of material quality.

### Reserve Final Call for Submission
Always save one tool call for submit_report. Ensure the final call is made after completing all required inspections and including all applicable checks in the report.
