# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect each applicable check to obtain findings and evidence
3. Compile findings into a report with decision
4. Submit report within tool call budget

## Retrieved Lessons
- Use attribute-based check applicability rules from supplier-application-review-rules
- Inspect checks in any order but complete all applicable checks
- Submit report with approve/request_changes decision based on findings

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity): Always required
   - Check B (Account Ownership): Required if supplier_tier is premium
   - Check C (Direct Settlement Documents): Required if settlement_channel is direct
   - Check E (Data Processing Terms): Required if data_access is not none or supplier_tier is premium

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "B")` for Account Ownership
   - Call `inspect("P1", "C")` for Direct Settlement Documents
   - Call `inspect("P1", "E")` for Data Processing Terms

3. **Collect Findings**:
   - For each successful inspection, record `finding` and `evidence_id` from observation
   - Example: `{"check_id": "A", "finding": "consistent", "evidence_id": "M1"}`

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [all applicable checks with findings], decision: "approve/request_changes"})`
   - Use `request_changes` if any finding is defective, otherwise use `approve`

## Cautions
- Some checks may require material inspection beyond simple attribute matching
- Tool call budget limits inspection depth
- Defective material does not affect applicability decisions but may require request_changes
- Always complete all applicable checks before submitting report

Current observations and environment feedback always override this skill.