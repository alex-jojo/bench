# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required checks, compile findings, and submit reports with appropriate decisions. The task class is Supplier Application Review.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a structured report
4. Submit report with approval or change request decision

## Retrieved Lessons
- **Check Applicability Schema**: Each check depends on at most two attributes (supplier-application-check-applicability-schema)
- **Attribute Evaluation**: Check C (direct settlement) is inapplicable for platform settlements (multi-select-pr12-r06)
- **Conditional Checks**: Check D (platform authorization) applies for platform settlements (multi-select-pr12-r20)
- **Data Access Rules**: Check E (data terms) applies for personal data access (multi-select-pr12-r13)
- **Always Applicable Checks**: Check A and B are always required (multi-select-pr12-r06)

## Execution Checklist
1. **Check Applicability**:
   - **Check A**: Always applicable (inspect with evidence_id=M1)
   - **Check B**: Always applicable (inspect with evidence_id=M2)
   - **Check D**: Applicable since settlement_channel=platform (inspect with evidence_id=M4)
   - **Check E**: Applicable since data_access=personal (inspect with evidence_id=M5)
   - **Check C and F**: Inapplicable based on attributes

2. **Inspect Checks**:
   - Use `inspect("P1", "A")`, `inspect("P1", "B")`, `inspect("P1", "D")`, and `inspect("P1", "E")`
   - Collect findings and evidence IDs from successful inspections

3. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `submit_report("P1", {checks: [...], decision: "approve"})` if all findings are consistent
   - Use `request_changes` if any applicable check has a defective finding

## Cautions
- **Tool Call Budget**: 12 calls available (reserve one for submission)
- **Defective Materials**: May require re-inspection but do not invalidate applicability rules
- **Attribute Dependencies**: Ensure checks depend on at most two attributes as per policy
- **Always Applicable Checks**: A and B must be inspected regardless of attributes

Current observations and environment feedback always override this skill.