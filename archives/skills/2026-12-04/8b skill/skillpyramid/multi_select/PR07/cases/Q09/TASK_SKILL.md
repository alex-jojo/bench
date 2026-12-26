# Supplier Application Review Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting a compliant report with approval or change request.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A-F)
2. Inspect each applicable check using the inspect tool
3. Compile findings with evidence IDs from inspection results
4. Submit a report with findings and decision based on consistency

## Retrieved Lessons
- Always inspect mandatory checks (A, E) regardless of attributes
- Platform settlement channel requires Check D inspection
- Personal data access requires Check E inspection
- Premium tier requires Check B inspection
- Onsite service requires Check F inspection
- Standard tier does not require Check B

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A (Entity Identity) - Always required
   - Check D (Platform Payment Authorization) - Settlement channel is platform
   - Check E (Data Processing Terms) - Data access is personal

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` for Entity Identity verification
   - Call `inspect("P1", "D")` for Platform authorization check
   - Call `inspect("P1", "E")` for Data processing terms validation

3. **Compile Findings**:
   - Collect `finding` and `evidence_id` from each successful inspection
   - Verify findings against material evidence (M1-M6)

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use "approve" if all findings are consistent, otherwise "request_changes"

## Cautions
- Always complete all applicable checks even if defects are found
- Verify attribute values match policy conditions (e.g., tier, channel, data access)
- Do not inspect non-applicable checks to conserve tool calls
- Handle defective findings by requesting changes but continue inspecting remaining checks

Current observations and environment feedback always override this skill.