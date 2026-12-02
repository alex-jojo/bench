# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, compiling findings, and submitting a decision.

## Possible Strategies
1. **Attribute Evaluation**: Use `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, and `settlement_region` to determine applicable checks.
2. **Check Selection**: 
   - Always inspect **A** (Entity identity) and **B** (Account ownership).
   - Inspect **D** (Platform payment authorization) if `settlement_channel == "platform"`.
   - Inspect **E** (Data processing terms) if `data_access == "personal"`.
3. **Inspection Order**: Prioritize mandatory checks (A, B) first, then conditional checks (D, E).
4. **Decision Making**: Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Retrieved Lessons
- **Check Applicability**: 
  - **A** and **B** are always required (from R14 and R20).
  - **D** applies if `settlement_channel == "platform"` (from R14).
  - **E** applies if `data_access == "personal"` (from R10 and R20).
- **Inspection Rules**: 
  - Inspect checks based on attribute values, not material quality.
  - Complete all applicable checks even after defects are found.
- **Budget Management**: Reserve one call for `submit_report`.

## Execution Checklist
1. **Inspect Check A** (Entity identity) using `inspect("P1", "A")`.
2. **Inspect Check B** (Account ownership) using `inspect("P1", "B")`.
3. **Inspect Check D** (Platform payment authorization) using `inspect("P1", "D")` (since `settlement_channel == "platform"`).
4. **Inspect Check E** (Data processing terms) using `inspect("P1", "E")` (since `data_access == "personal"`).
5. **Compile Findings**: Collect `finding` and `evidence_id` from each inspection.
6. **Submit Report**: Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`.

## Cautions
- **Attribute Dependencies**: Ensure checks are selected based on attribute values, not material quality.
- **Tool Call Budget**: Limit inspections to 12 calls, reserving one for submission.
- **Defective Material**: A defective finding does not invalidate applicability rules.
- **Unresolved Cases**: Check C and F may require further testing in future cases.

Current observations and environment feedback always override this skill.