# Supplier Application Review Policy (Attribute-Based)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of six supplier application checks (A-F) are required based on combinations of five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Identify attributes from the application profile.
2. Select applicable checks based on attribute conditions:
   - Check C if settlement_channel = direct
   - Check D if settlement_channel = platform
   - Check E if data_access = personal or anonymous
   - Check F if onsite_service = true
   - Check B if supplier_tier = standard
   - Check A if data_access ≠ none
3. Inspect all applicable checks using the inspect tool.
4. Submit report with findings and evidence IDs.

## Retrieved Lessons
- **supplier-application-review-policy-attribute-based**: Establishes attribute-based conditional logic for check applicability.
- **multi-select-pr05-r02**: Demonstrates handling of data_access=none and supplier_tier=standard profiles.
- **multi-select-pr05-r18**: Shows proper use of settlement_channel=platform and supplier_tier=standard attributes.

## Execution Checklist
1. **Identify Attributes**:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: false
   - supplier_tier: standard

2. **Select Applicable Checks**:
   - **Check B**: Required when supplier_tier = standard (from multi-select-pr05-r18).
   - **Check D**: Required when settlement_channel = platform (from multi-select-pr05-r02).
   - **Check A**: Not required (data_access = none).
   - **Check C**: Not required (settlement_channel ≠ direct).
   - **Check E**: Not required (data_access = none).
   - **Check F**: Not required (onsite_service = false).

3. **Inspect Checks**:
   - Call `inspect("P1", "B")` to verify account ownership.
   - Call `inspect("P1", "D")` to verify platform payment authorization.

4. **Submit Report**:
   - Include findings and evidence IDs for checks B and D.
   - Use `approve` if all findings are consistent; `request_changes` if any defective material is found.

## Cautions
- **Single-Example Limitations**: Rules for Check B and D are based on limited data. Confirm with additional trajectories if available.
- **Attribute Conflicts**: Ensure no conflicting attributes (e.g., data_access = none but Check A might still apply in some cases).
- **Budget Constraints**: Prioritize inspecting checks with confirmed conditions (e.g., D) to avoid exhausting the 12-call budget.

Current observations and environment feedback always override this skill.