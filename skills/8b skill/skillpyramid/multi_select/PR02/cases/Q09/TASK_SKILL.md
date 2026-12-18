# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying attribute-based check applicability rules, inspect applicable checks, and decide approval status based on material consistency.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks to gather evidence
3. Compile findings and submit final decision based on material consistency

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check A (Entity Identity) is always applicable
  - Check D (Platform Payment Authorization) applies when settlement_channel is platform
  - Check E (Data Processing Terms) applies when data_access is personal
- **Inspection Workflow**: 
  - Inspect checks in any order
  - Always inspect checks with unconditional applicability (Check A)
  - Complete all checks even if defects are found
- **Submission Requirements**: 
  - Include all applicable checks with findings and evidence IDs
  - Use `request_changes` if any finding is defective

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity): Always applicable
   - Check D (Platform Payment Authorization): settlement_channel is platform
   - Check E (Data Processing Terms): data_access is personal
   - Check B, C, F are not applicable based on current attributes

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "D")` for Platform Payment Authorization
   - Call `inspect("P1", "E")` for Data Processing Terms

3. **Collect Findings**:
   - For each successful inspection, record `finding` and `evidence_id` from material_handles:
     - Check A: evidence_id = "M1"
     - Check D: evidence_id = "M4"
     - Check E: evidence_id = "M5"

4. **Submit Report**:
   - Use `submit_report("P1", {checks: [...], decision: "approve"})` if all findings are consistent
   - Use `decision: "request_changes"` if any finding is defective

## Cautions
- Ensure checks are applied based on exact attribute combinations
- Handle defective materials appropriately by inspecting all applicable checks
- Reserve the final submission call for the last step
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.