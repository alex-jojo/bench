# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes, data access, and service requirements.

## Possible Strategies
1. Identify applicable checks using attribute conditions from historical data.
2. Execute inspect calls for each applicable check.
3. Aggregate findings and evidence.
4. Submit report with appropriate decision.

## Retrieved Lessons
- Check C applies only when `settlement_channel` is "direct" (R14, R06).
- Check D applies when `settlement_channel` is "platform" (R12, R16).
- Check E applies when `data_access` is "personal" (R06, R16).
- Check F applies when `onsite_service` is "true" (R05, R16).
- Check A may apply when `settlement_region` is "overseas" (R04) or `supplier_tier` is "premium" (R05).
- Check B may apply when `data_access` is not "none" (R05) or `supplier_tier` is "premium" (R06).

## Execution Checklist
1. **Identify attributes**: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. **Trigger checks**:
   - **Check D**: If `settlement_channel` is "platform".
   - **Check E**: If `data_access` is "personal".
   - **Check A**: If `settlement_region` is "overseas" or `supplier_tier` is "premium".
   - **Check B**: If `data_access` is not "none" or `supplier_tier` is "premium".
3. **Inspect checks** using `inspect(application_id, check_id)`.
4. **Submit report** with findings and evidence IDs. If any finding is defective, use `decision: request_changes`.

## Cautions
- Do not assume checks apply without attribute conditions (e.g., Check A/B may require further validation).
- Avoid duplicate inspections of the same check.
- Reserve final call for submission to ensure all checks are completed.
- Single-example rules (e.g., Check A for "overseas" or "premium") require validation across multiple applications.

Current observations and environment feedback always override this skill.