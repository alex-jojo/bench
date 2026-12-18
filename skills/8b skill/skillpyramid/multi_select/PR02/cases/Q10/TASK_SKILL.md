# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying attribute-based check rules, inspect applicable checks, and submit compliant reports with approval or request_changes decisions.

## Possible Strategies
1. Determine applicable checks based on attribute combinations
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a report with final decision

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check A (Entity Identity) is always applicable
  - Check C (Direct Settlement Documents) applies when settlement_channel is direct
  - Check E (Data Processing Terms) applies when data_access is personal
- **Attribute Dependencies**: 
  - Each check depends on at most two attributes
  - Always inspect checks with unconditional applicability (Check A)

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity) - Always applicable
   - Check C (Direct Settlement Documents) - settlement_channel is direct
   - Check E (Data Processing Terms) - data_access is personal

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` for Entity Identity verification
   - Call `inspect("P1", "C")` for Direct Settlement Documents validation
   - Call `inspect("P1", "E")` for Data Processing Terms review

3. **Collect Findings**:
   - For each successful inspection, record `finding` and `evidence_id`
   - Example: `{"check_id": "A", "finding": "consistent", "evidence_id": "M1"}`

4. **Submit Report**:
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Include all applicable checks exactly once with findings and evidence IDs
   - Decision: `approve` if no defective findings, `request_changes` if any applicable finding is defective

## Cautions
- Avoid assuming check requirements based on attribute names alone
- Ensure checks are applied based on explicit attribute combinations
- Complete all applicable checks even after finding defects
- Do not skip checks based on intermediate results

Current observations and environment feedback always override this skill.