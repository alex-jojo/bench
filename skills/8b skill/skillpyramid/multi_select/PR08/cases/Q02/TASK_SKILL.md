# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by determining check applicability based on attribute combinations and submitting a comprehensive report.

## Possible Strategies
1. Prioritize mandatory checks (A and B) for entity identity and account ownership
2. Evaluate conditional checks (C, E) based on settlement_channel, data_access, and supplier_tier
3. Use attribute interactions to determine check requirements
4. Submit findings with evidence IDs and make approval decision

## Retrieved Lessons
- Always-required checks A and B must be inspected first (from multi-select-pr08-r06)
- Conditional checks depend on attribute combinations (from supplier-checks-applicability)
- Premium tier applications require special attention to data processing terms (from multi-select-pr08-r18)

## Execution Checklist
1. **Inspect Mandatory Checks**
   - Use `inspect(P1, "A")` for Entity identity verification
   - Use `inspect(P1, "B")` for Account ownership verification

2. **Evaluate Conditional Checks**
   - **Check C**: `inspect(P1, "C")` since settlement_channel is direct
   - **Check E**: `inspect(P1, "E")` since data_access is anonymous and supplier_tier is premium

3. **Submit Report**
   - Include findings from all applicable checks with evidence IDs
   - Use `request_changes` if any findings are defective
   - Approve if all checks pass without defects

## Cautions
- Always inspect mandatory checks (A and B) first
- Verify attribute interactions for conditional checks
- Do not assume check requirements based on tier names
- Ensure all findings are included in the report

Current observations and environment feedback always override this skill.