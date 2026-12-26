# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and compliance reporting based on profile attributes.

## Possible Strategies
1. Identify applicable checks using profile attributes (settlement_channel, data_access, onsite_service, supplier_tier).
2. Inspect each applicable check using the `inspect` tool.
3. Submit a report with findings and decision based on inspection results.

## Retrieved Lessons
- **multi-select-pr03-r17**: Check D applies when settlement_channel is platform. Check E is excluded when data_access is none. Check F is conditional on onsite_service.
- **multi-select-pr03-r19**: Check B may depend on data_access and supplier_tier. Check A may be always required.
- **multi-select-pr03-r18**: Check C applies when settlement_channel is direct. Check D applies when settlement_channel is platform.

## Execution Checklist
1. **Identify attributes**: settlement_channel (platform), data_access (none), onsite_service (false), supplier_tier (standard).
2. **Select applicable checks**:
   - **Check D**: settlement_channel is platform → apply.
   - **Check A**: Tentatively apply (always required in some cases).
   - **Check B**: Tentatively apply (always required in some cases).
   - **Check C**: settlement_channel is platform → skip.
   - **Check E**: data_access is none → skip.
   - **Check F**: onsite_service is false → skip.
3. **Inspect checks**:
   - Call `inspect(P1, D)` to validate platform payment authorization.
   - Call `inspect(P1, A)` to verify entity identity.
   - Call `inspect(P1, B)` to confirm account ownership.
4. **Aggregate findings**:
   - Use returned `finding` and `evidence_id` for each check.
5. **Submit report**:
   - If all findings are consistent → approve.
   - If any finding is defective → request_changes.

## Cautions
- **Check A and B**: Rules are uncertain; inspect even if attributes don't clearly indicate applicability.
- **Check D**: Critical for platform settlements; must be inspected.
- **Check C/E/F**: Not applicable based on current profile attributes.
- **Environment feedback**: Always overrides this skill if new data contradicts assumptions.

Current observations and environment feedback always override this skill.