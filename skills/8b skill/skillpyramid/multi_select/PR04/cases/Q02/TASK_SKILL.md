# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required materials, and submitting compliant reports with final decisions.

## Possible Strategies
1. **Attribute-Based Applicability Check**: Use public attributes (settlement_channel, data_access, supplier_tier, etc.) to determine which checks are required.
2. **Sequential Inspection**: Inspect checks in the order: A (always required), B (if premium tier), C (if direct channel).
3. **Report Submission**: Compile findings and evidence IDs from inspections to determine approve/request_changes.

## Retrieved Lessons
- **check-applicability-attribute-rules**: Checks depend on at most two attributes. Check A is always required.
- **multi-select-pr04-r20**: Use attribute rules to identify applicable checks. For example:
  - Check B applies if `supplier_tier == "premium"`.
  - Check C applies if `settlement_channel == "direct"`.
- **multi-select-pr04-r17**: Inspect all applicable checks, then submit findings with `approve` if consistent.

## Execution Checklist
1. **Determine Applicable Checks**:
   - **Check A (Entity Identity)**: Always required.
   - **Check B (Account Ownership)**: Required if `supplier_tier == "premium"`.
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.
   - **Check D, E, F**: Not applicable based on current attributes.

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")`, `inspect("P1", "B")`, and `inspect("P1", "C")`.
   - Collect findings and evidence IDs from each inspection.

3. **Submit Report**:
   - Use findings from inspections to populate the report.
   - Decision: `approve` if all findings are consistent; `request_changes` if any findings are defective.

## Cautions
- **Attribute Dependency**: Ensure checks are applied based on exact attribute values (e.g., `data_access == "anonymous"` excludes Check E).
- **Material Verification**: Confirm all required materials are inspected before submission.
- **Budget Management**: Reserve one call for submission; avoid redundant inspections.

Current observations and environment feedback always override this skill.