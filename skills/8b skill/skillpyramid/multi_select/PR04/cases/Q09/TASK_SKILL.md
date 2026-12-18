# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting checks based on attribute-driven applicability rules and submit a compliant review report.

## Possible Strategies
1. Use attribute-based rules to determine applicable checks
2. Prioritize inspections based on attribute conditions
3. Collect findings and evidence IDs from inspections
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- Attribute-based check applicability rules from check-applicability-attribute-rules
- Inspection order from multi-select-pr04-r16
- Submission protocol from multi-select-pr04-r20

## Execution Checklist
1. **Check A (Entity Identity)**: Always inspect first
   - Use `inspect("P1","A")`
   - Expected finding: consistent (no mismatch)
   - Evidence ID: M1

2. **Check E (Data Processing Terms)**: Apply because data_access=personal
   - Use `inspect("P1","E")`
   - Verify purpose limitations, access controls, deletion terms
   - Expected finding: consistent
   - Evidence ID: M5

3. **Check D (Platform Payment Authorization)**: Apply because settlement_channel=platform
   - Use `inspect("P1","D")`
   - Validate authorizing entity and signature verification
   - Expected finding: consistent
   - Evidence ID: M4

4. **Submit Report**:
   - Use `submit_report("P1",{checks:[...],decision:"approve"})`
   - Include all applicable checks with findings and evidence IDs
   - Decision: approve if all findings are consistent

## Cautions
- Strictly follow attribute-based rules from retrieved skills
- Never inspect checks not indicated by attribute conditions
- Always complete all applicable checks before submission
- Current observations override all pre-defined rules

Current observations and environment feedback always override this skill.