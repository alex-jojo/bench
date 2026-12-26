# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required materials, and submitting decisions to approve or request changes.

## Possible Strategies
1. Determine applicable checks using attribute rules
2. Inspect each applicable check to obtain findings and evidence
3. Compile findings into a structured report
4. Submit report with approval or change request decision

## Retrieved Lessons
- Use attribute-based conditions to determine check applicability
- Always inspect mandatory checks (A, E)
- Complete all applicable checks regardless of defects
- Use exact policy conditions for attribute evaluation

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity): Always required
   - Check C (Direct Settlement Documents): Settlement channel is direct
   - Check E (Data Processing Terms): Data access is anonymous

2. **Inspect Materials**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "C")` to validate direct settlement documents
   - Call `inspect("P1", "E")` to confirm data processing terms

3. **Compile Findings**:
   - Collect `finding` and `evidence_id` from each inspection
   - Verify consistency of findings with material evidence

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use "request_changes" if any findings are defective

## Cautions
- Ensure all applicable checks are completed before submission
- Handle defective findings by requesting changes but continue inspecting remaining checks
- Attribute values must match exact policy conditions (e.g., "standard" tier, "direct" channel)
- Budget constraints may limit the number of inspections before submission

Current observations and environment feedback always override this skill.