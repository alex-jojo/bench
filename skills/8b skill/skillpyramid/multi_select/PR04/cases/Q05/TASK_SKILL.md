# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks using attribute-based rules, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks:
   - Check A (Entity identity): Always required
   - Check B (Account ownership): Required if supplier_tier == "premium"
   - Check C (Direct settlement documents): Required if settlement_channel == "direct"
   - Check F (Onsite staff credentials): Required if onsite_service == true
2. Inspect all applicable checks in any order
3. Submit findings with evidence IDs and make decision based on consistency

## Retrieved Lessons
- Attribute-based check applicability:
  - Check C applies when settlement_channel is "direct"
  - Check B applies when supplier_tier is "premium"
  - Check F applies when onsite_service is true
  - Check A is always required
- Fixed review policy: Complete all applicable checks before submission
- Defective findings require request_changes decision

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity identity) - Always required
   - Check B (Account ownership) - supplier_tier is "premium"
   - Check C (Direct settlement documents) - settlement_channel is "direct"
   - Check F (Onsite staff credentials) - onsite_service is true

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to check account ownership
   - Call `inspect("P1", "C")` to validate direct settlement documents
   - Call `inspect("P1", "F")` to verify onsite staff credentials

3. **Collect Findings**:
   - Store `finding` and `evidence_id` from each inspection

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use "approve" if all findings are consistent
   - Use "request_changes" if any finding is defective

## Cautions
- Verify attribute values match check conditions before inspection
- Ensure all applicable checks are inspected before submission
- Handle defective findings by inspecting additional material if needed
- Reserve at least 2 tool calls for unexpected errors

Current observations and environment feedback always override this skill.