# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using predefined checks and submit a report based on findings.

## Possible Strategies
1. Map checks to attributes using the organization's fixed policy.
2. Execute inspections for applicable checks.
3. Compile findings and make a decision based on consistency.

## Retrieved Lessons
- **multi-select-pr05-r15**: Keywords like "access", "channel", "data", "direct", "none", "onsite", "region", "settlement", "tier" indicate check applicability.
- **multi-select-pr05-r02**: Check applicability depends on attributes, not check names.
- **multi-select-pr05-r08**: Use the `inspect` function for each applicable check.
- **multi-select-pr05-r09**: Decision is "approve" if all findings are consistent, else "request_changes".
- **multi-select-pr05-r11**: Attribute-check mapping requires explicit policy knowledge.
- **multi-select-pr05-r14**: Report must include all applicable checks with findings and evidence IDs.

## Execution Checklist
1. **Identify Applicable Checks**: 
   - Check B (Account ownership) applies if `supplier_tier` is "standard".
   - Check C (Direct settlement documents) applies if `settlement_channel` is "direct".
   - Check F (Onsite staff credentials) applies if `onsite_service` is true.
   - Other checks (A, D, E) are not applicable based on current attributes.

2. **Inspect Applicable Checks**:
   - Use `inspect(application_id, "B")` for Check B.
   - Use `inspect(application_id, "C")` for Check C.
   - Use `inspect(application_id, "F")` for Check F.

3. **Compile Findings**:
   - Collect `finding` and `evidence_id` from each inspection.

4. **Make Decision**:
   - If all findings are "consistent", submit "approve".
   - If any finding is defective, submit "request_changes".

5. **Submit Report**:
   - Use `submit_report(application_id, report)` with collected findings and decision.

## Cautions
- Do not assume check applicability based on check names; use attribute-based logic.
- Ensure all applicable checks are inspected even if a defect is found.
- Use only the current action space commands (`inspect`, `submit_report`).
- The final decision depends on all applicable checks, not just the first defect found.

Current observations and environment feedback always override this skill.