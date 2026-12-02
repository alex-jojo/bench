# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attributes, performing inspections, and submitting compliant reports for approval or change requests.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A, B, D, E)
2. Execute inspections for each applicable check
3. Compile findings with evidence IDs from inspection results
4. Submit report with approval or change requests based on findings

## Retrieved Lessons
- Apply check applicability rules from retrieved skill to determine required inspections
- Always inspect checks even if material is defective
- Use attribute values to determine check requirements

## Execution Checklist
1. **Check Applicability**  
   - Inspect A (Entity identity) - Verify applicant name matches credential (material_handle: M1)
   - Inspect B (Account ownership) - Compare account owner's entity ID with applicant (material_handle: M2)
   - Inspect D (Platform payment authorization) - Validate authorizing entity and signature (material_handle: M4)
   - Inspect E (Data processing terms) - Confirm purpose limitations, access controls, deletion terms (material_handle: M5)

2. **Collect Evidence**  
   - For each successful inspection, record finding and evidence_id from observation

3. **Submit Report**  
   - Call submit_report with all applicable checks, findings, and evidence IDs
   - Decision: approve if all findings are consistent, request_changes if any defects found

## Cautions
- Ensure attribute-based applicability checks are correctly applied
- Handle inspection failures by retrying or flagging defects
- Monitor tool_call_budget (12 calls max) and reserve one call for submission
- Verify findings against historical trajectories for consistency

Current observations and environment feedback always override this skill.