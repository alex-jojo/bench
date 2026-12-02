

## Check Coverage Rule
Always inspect all checks that apply to the application based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Complete all applicable checks regardless of findings before submitting. Do not stop inspections after discovering defects.

## Check Applicability
Evaluate all checks against attribute pairs using the policy's Boolean conditions. Inspect every check matching at least one attribute pair. Reward 0 indicates inapplicability but does not justify stopping inspections.

## Report Completeness
Include every check with reward 1 in the report after full inspection. Use findings and evidence IDs from successful inspections. Do not omit checks based on inspection order or intermediate rewards.

## Submit After Exhausting Inspection Budget
Reserve the final tool call for submit_report. Only call submit_report after inspecting all applicable checks and exhausting the inspection budget, ensuring complete coverage of requirements.
