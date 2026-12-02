# Supplier Application Review Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Reviews supplier applications by determining applicable checks based on attributes and submits findings using the inspect and submit_report tools.

## Possible Strategies
1. Analyze application attributes to determine applicable checks
2. Inspect required checks using the inspect tool
3. Compile findings and evidence IDs from inspections
4. Submit comprehensive report with final decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability (settlement_channel, onsite_service, data_access, supplier_tier)
- Delegate settlement-channel-specific checks (C/D) to shared skill
- Always inspect checks A/B for premium-tier applications
- Inspect check E when data_access is personal/anonymous
- Inspect check F when onsite_service is true

## Execution Checklist
1. **Identify Applicable Checks**  
   - Check A (Entity Identity) - Always required for premium tier  
   - Check B (Account Ownership) - Always required for premium tier  
   - Check C (Direct Settlement Documents) - Required when settlement_channel is direct  
   - Check F (Onsite Staff Credentials) - Required when onsite_service is true  

2. **Inspect Materials**  
   - Call `inspect("P1", "A")` for Entity Identity  
   - Call `inspect("P1", "B")` for Account Ownership  
   - Call `inspect("P1", "C")` for Direct Settlement Documents  
   - Call `inspect("P1", "F")` for Onsite Staff Credentials  

3. **Submit Report**  
   - Call `submit_report("P1", {checks: [A, B, C, F], decision: "approve"})` if all findings are consistent  
   - Use `request_changes` if any check has defective findings  

## Cautions
- Tool_call_budget is limited to 12 calls (inspect uses 1 call per check, submit_report uses 1 call)
- Ensure all applicable checks are inspected before submission
- Verify findings match inspection results
- Premium tier requires checks A and B to be inspected
- Direct settlement channel requires check C to be inspected
- Onsite service requires check F to be inspected

Current observations and environment feedback always override this skill.