

### Attribute-Driven Check Selection
- Use settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier to determine applicable checks for systematic evaluation.

## Rule: Complete All Applicable Checks
Always inspect every check that receives a reward > 0 during the episode. Verify the number of checks in the report matches the number of applicable checks identified during the review. Only call submit_report after exhausting all applicable checks, even if defects are found. Reserve one call for final submission.

## Reward Utilization
Prioritize checks with reward 1 (applicable) to ensure all required inspections are completed before submission.

Ensure all applicable checks are included in the report. After inspecting all required checks, verify the report contains every applicable check exactly once with its finding and evidence ID.
