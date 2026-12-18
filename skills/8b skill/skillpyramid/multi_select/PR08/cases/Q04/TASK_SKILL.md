# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by inspecting mandatory checks (A and B) and conditional checks (C-F) based on attributes like settlement_channel, data_access, and onsite_service. Submit findings and decide approve/request_changes.

## Possible Strategies
1. **Mandatory Checks (A and B)**: Always inspect entity identity (A) and account ownership (B) using reusable skill logic.
2. **Conditional Checks (C-F)**: Evaluate based on attribute combinations:
   - **Check C**: If `settlement_channel == "direct"`
   - **Check E**: If `data_access == "personal"`
   - **Check D**: If `settlement_channel == "platform"`
   - **Check F**: If `onsite_service == true`
3. **Submit Report**: Include findings for all applicable checks and use `approve` or `request_changes` based on results.

## Retrieved Lessons
- **Mandatory Checks (A/B)**: Always required regardless of other attributes (from `multi-select-pr08-r16` and `supplier-checks-applicability`).
- **Conditional Checks (C-E)**: Triggered by specific attribute values (from `multi-select-pr08-r05` and `multi-select-pr08-r18`).
- **Defective Material**: Requires `request_changes` but does not invalidate check applicability (from `supplier-checks-applicability`).

## Execution Checklist
1. **Inspect Mandatory Checks**:
   - Use `inspect("P1", "A")` for entity identity (always required).
   - Use `inspect("P1", "B")` for account ownership (always required).

2. **Evaluate Conditional Checks**:
   - **Check C (Direct Settlement Documents)**: `settlement_channel == "direct"` → inspect("P1", "C").
   - **Check E (Data Processing Terms)**: `data_access == "personal"` → inspect("P1", "E").
   - **Check D (Platform Payment Authorization)**: `settlement_channel == "platform"` → inspect("P1", "D").
   - **Check F (Onsite Staff Credentials)**: `onsite_service == true` → inspect("P1", "F").

3. **Submit Report**:
   - Compile findings from all applicable checks.
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`.

## Cautions
- **Mandatory Checks**: A and B must always be inspected, even if other attributes suggest otherwise.
- **Attribute Dependencies**: Conditional checks (C-F) depend on specific attribute values; do not inspect unless conditions are met.
- **Defective Findings**: Use `request_changes` if any applicable check has a defective finding, but continue inspecting all required checks.

Current observations and environment feedback always override this skill.