# Supplier Application Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check applicability and submit findings according to organizational policy

## Possible Strategies
1. Map check requirements to current attributes (settlement_channel, data_access, onsite_service, supplier_tier)
2. Execute inspections for applicable checks in parallel
3. Aggregate findings to determine approval status
4. Submit report with evidence IDs and decision

## Retrieved Lessons
- Use settlement_channel to determine platform authorization check applicability (check D)
- Data access tier (personal) requires data processing terms verification (check E)
- Onsite_service flag triggers staff credential verification (check F)
- Premium supplier tier may require additional checks not specified in current policy

## Execution Checklist
1. Use inspect(P1, D) to verify platform payment authorization
2. Use inspect(P1, E) to check data processing terms compliance
3. Use inspect(P1, F) to validate onsite staff credentials
4. Use inspect(P1, B) to verify account ownership for premium tier
5. Collect findings and evidence IDs from each inspection
6. If any finding is defective (e.g., platform_authorization_invalid), submit report with request_changes
7. If all findings are consistent, submit report with approve decision

## Cautions
- Do not assume check applicability without explicit attribute mapping
- Ensure each check is only reported once with correct evidence ID
- Reserve final call for submit_report even if defects are found
- Verify that all applicable checks are inspected before submission

Current observations and environment feedback always override this skill.