# Supplier Application Review Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by evaluating check applicability based on attribute combinations and submitting required findings to approve or request changes.

## Possible Strategies
1. Determine applicable checks using attribute relationships
2. Inspect each applicable check's material facts
3. Compile findings and evidence IDs
4. Submit a report with decision (approve/request_changes)

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check C (Direct settlement documents) applies when settlement_channel is direct
  - Check A and B are always required
  - Other checks depend on specific attribute values

## Execution Checklist
1. **Check Applicability**:
   - Check A (Entity identity): Always required
   - Check B (Account ownership): Always required
   - Check C (Direct settlement documents): Required if settlement_channel is direct (current value: direct)
   - Other checks (D, E, F) not applicable based on current attributes

2. **Inspect Materials**:
   - Call `inspect("P1", "A")` for Entity identity (material M1)
   - Call `inspect("P1", "B")` for Account ownership (material M2)
   - Call `inspect("P1", "C")` for Direct settlement documents (material M3)

3. **Compile Findings**:
   - Collect `finding` and `evidence_id` from successful inspections
   - Use findings to determine material consistency

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Reserve one call for submission (total 12 calls allowed)

## Cautions
- Always inspect all applicable checks even if material defects are found
- Attribute dependencies may change applicability (e.g., settlement_region affects other checks)
- Ensure no duplicate checks in the report
- Current observations override all prior assumptions

Current observations and environment feedback always override this skill.