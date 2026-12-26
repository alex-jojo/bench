# Supplier Application Review Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations and submitting findings using inspection results.

## Possible Strategies
1. Identify applicable checks using attribute relationships
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs
4. Submit final report with approval or change request

## Retrieved Lessons
- **Check C/D Applicability**: Use settlement_channel to determine between direct (C) and platform (D) checks
- **Check E Applicability**: Apply when data_access is "anonymous"
- **Check A/B Applicability**: Always required but no attribute correlation observed
- **Check F Applicability**: Apply when onsite_service is true

## Execution Checklist
1. **Determine Applicable Checks**:
   - **Check C**: Settlement channel is "direct" (current value: direct)
   - **Check E**: Data access is "anonymous" (current value: anonymous)
   - **Check A**: Always applicable
   - **Check B**: Always applicable

2. **Inspect Materials**:
   - **Check C**: Call `inspect("P1", "C")` with material handle "M3"
   - **Check E**: Call `inspect("P1", "E")` with material handle "M5"
   - **Check A**: Call `inspect("P1", "A")` with material handle "M1"
   - **Check B**: Call `inspect("P1", "B")` with material handle "M2"

3. **Submit Report**:
   - After collecting findings, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Ensure correct attribute values for check applicability
- Verify material handles match check requirements
- Maintain inspection order flexibility
- Use "request_changes" if any check has defective findings
- Complete all applicable checks regardless of findings

Current observations and environment feedback always override this skill.