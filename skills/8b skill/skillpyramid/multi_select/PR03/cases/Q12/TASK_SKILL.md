# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required materials, and submitting a compliant report with decision (approve/request_changes).

## Possible Strategies
1. Determine applicable checks using attribute combinations derived from historical patterns.
2. Inspect required materials for each applicable check.
3. Compile findings and evidence IDs from inspections.
4. Submit a report with decision based on compliance.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable (no attribute dependency observed).
- **Check B (Account Ownership)**: Applicable when `data_access == "none"`.
- **Check D (Platform Payment Authorization)**: Applicable when `settlement_channel == "platform"`.
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service == true`.
- **Check E (Data Processing Terms)**: Not applicable when `data_access == "none"`.
- **Check C (Direct Settlement Documents)**: Not applicable when `settlement_channel == "platform"`.

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A: Always applicable.
   - Check B: `data_access == "none"` → applicable.
   - Check D: `settlement_channel == "platform"` → applicable.
   - Check F: `onsite_service == true` → applicable.
   - Check E: `data_access == "none"` → inapplicable.
   - Check C: `settlement_channel == "platform"` → inapplicable.

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` → Verify entity identity.
   - Call `inspect("P1", "B")` → Verify account ownership.
   - Call `inspect("P1", "D")` → Verify platform authorization.
   - Call `inspect("P1", "F")` → Verify onsite credentials.

3. **Submit Report**:
   - Use `submit_report("P1", {checks: [A, B, D, F findings], decision: "approve/request_changes"})`.

## Cautions
- Assumes check conditions from historical data; actual applicability depends on exact attribute combinations.
- Material validity must be verified through inspections.
- Reserve one call for `submit_report` (12th call).
- If any finding is defective (e.g., `account_owner_mismatch`), use `request_changes`.
Current observations and environment feedback always override this skill.