# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting attribute-dependent checks and submitting compliant reports based on the organization's fixed review policy.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect checks in the order: A → C → E → F
3. Collect findings and evidence IDs from inspections
4. Submit report with approval or change request decision

## Retrieved Lessons
- Attribute-based check applicability rules from check-applicability-attribute-rules
- Inspection order and reporting logic from multi-select-pr04-r16
- Verification rules from multi-select-pr04-r20

## Execution Checklist
1. **Inspect Check A (Entity Identity)**: Always required
   - Command: `inspect("P1", "A")`
   - Expected finding: "consistent" (no identity mismatch)

2. **Inspect Check C (Direct settlement documents)**: 
   - Condition: settlement_channel == "direct" (true)
   - Command: `inspect("P1", "C")`
   - Verify document validity and issuer records

3. **Inspect Check E (Data processing terms)**: 
   - Condition: data_access == "personal" (true)
   - Command: `inspect("P1", "E")`
   - Confirm purpose limitations and deletion terms

4. **Inspect Check F (Onsite staff credentials)**: 
   - Condition: onsite_service == true (true)
   - Command: `inspect("P1", "F")`
   - Validate staff credentials and employer match

5. **Submit Report**:
   - Command: `submit_report("P1", {checks: [...], decision: "approve"})`
   - Include findings and evidence IDs from all applicable checks
   - Use "request_changes" if any check has a defective finding

## Cautions
- Follow attribute-based rules strictly (max 2 attributes per check)
- Never assume requirements based on check names
- Complete all applicable checks before submission
- Monitor tool_call_budget (max 12 calls)

Current observations and environment feedback always override this skill.