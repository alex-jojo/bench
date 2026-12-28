# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Evaluate each check's dependency on attributes**:
   - Check A (Entity Identity): Always required.
   - Check B (Account Ownership): Always required.
   - Check C (Direct Settlement Documents): Required when `settlement_channel == "direct"`.
   - Check F (Onsite Staff Credentials): Required when `onsite_service == true`.

2. **Determine applicability based on policy**:
   - Apply checks based on the five public attributes and fixed review policy.
   - Include all checks that match the conditions derived from the attributes.

3. **Submit report with findings**:
   - Include only applicable checks with their findings and evidence IDs.
   - Use `approve` if all findings are consistent; use `request_changes` if any defect is found.

## Retrieved Lessons
- **Check A**: Always required, regardless of attributes (multi-select-pr10-r14, multi-select-pr10-r18).
- **Check B**: Always required, regardless of attributes (multi-select-pr10-r14, multi-select-pr10-r18).
- **Check C**: Required when `settlement_channel == "direct"` (multi-select-pr10-r14, multi-select-pr10-r18).
- **Check F**: Required when `onsite_service == true` (multi-select-pr10-r14, multi-select-pr10-r18).

## Execution Checklist
1. **Inspect Check A**:
   - **Action**: `inspect("P1", "A")`
   - **Check**: Entity identity consistency.

2. **Inspect Check B**:
   - **Action**: `inspect("P1", "B")`
   - **Check**: Account ownership consistency.

3. **Inspect Check C**:
   - **Action**: `inspect("P1", "C")`
   - **Check**: Direct settlement documents validity.

4. **Inspect Check F**:
   - **Action**: `inspect("P1", "F")`
   - **Check**: Onsite staff credentials validity.

5. **Submit Report**:
   - **Action**: `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- **Attribute Overrides**: Attribute values may override default applicability rules (e.g., `data_access == "none"` may exclude Check E).
- **Uninspected Checks**: Check D (Platform Payment Authorization) and Check E (Data Processing Terms) are not required in this case but may apply in other scenarios.
- **Policy Consistency**: Always follow the fixed review policy, even if it conflicts with prior examples.

Current observations and environment feedback always override this skill.