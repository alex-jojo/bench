# Supplier Application Review Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting a compliant report with findings and evidence IDs.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect each applicable check to gather findings and evidence IDs
3. Submit a report with all applicable checks and a decision (approve/request_changes)

## Retrieved Lessons
- Use attribute-based conditions to determine check applicability (from supplier-application-check-applicability-rules)
- Always inspect checks even if material is defective
- No attribute interactions are explicitly supported

## Execution Checklist
1. **Check Applicability**  
   - Inspect **A (Entity identity)**: Always required  
   - Inspect **B (Account ownership)**: Always required  
   - Inspect **D (Platform payment authorization)**: Required when settlement_channel == "platform"  

2. **Inspect Applicable Checks**  
   - Use `inspect("P1", "A")` for Entity identity verification  
   - Use `inspect("P1", "B")` for Account ownership validation  
   - Use `inspect("P1", "D")` for Platform payment authorization check  

3. **Submit Report**  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  
   - Decide "approve" if all findings are consistent, otherwise "request_changes"

## Cautions
- Verify attributes against applicability rules before inspection
- Do not inspect non-applicable checks to conserve tool calls
- Submit the report only after inspecting all applicable checks
- Handle defective findings by requesting changes but continue inspecting remaining checks

Current observations and environment feedback always override this skill.