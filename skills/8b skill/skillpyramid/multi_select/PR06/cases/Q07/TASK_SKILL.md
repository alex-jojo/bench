# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required documentation, and submitting compliant reports with approve/request_changes decisions.

## Possible Strategies
1. Analyze application attributes to determine applicable checks
2. Inspect all applicable checks for material consistency
3. Compile findings into a compliant submission report

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Checks A and B are always required
  - Check C required when settlement_channel is direct
  - Check F required when onsite_service is true
  - Checks D and E have conditional requirements based on other attributes

## Execution Checklist
1. **Check Applicability**:
   - Check A (Entity identity): Always required
   - Check B (Account ownership): Always required
   - Check C (Direct settlement documents): settlement_channel is direct
   - Check F (Onsite staff credentials): onsite_service is true

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to verify account ownership
   - Call `inspect("P1", "C")` to validate direct settlement documents
   - Call `inspect("P1", "F")` to verify onsite staff credentials

3. **Submit Report**:
   - Compile findings from inspections
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Continue inspecting all checks even if defects are found
- Prioritize checks with material defects for request_changes
- Ensure no duplicate checks in the report
- Monitor tool_call_budget (12 calls max)

Current observations and environment feedback always override this skill.