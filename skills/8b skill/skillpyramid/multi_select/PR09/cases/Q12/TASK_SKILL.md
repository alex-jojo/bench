# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability, atomic identity/credentials validation, and conditional inspection workflow.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks using the inspect tool
3. Compile findings and evidence IDs
4. Submit report with approval or change request decision

## Retrieved Lessons
- Reuse atomic checks for entity identity (Check A) and onsite credentials (Check F)
- Platform payment (settlement_channel: platform) requires authorization check (Check D)
- Onsite service (onsite_service: true) requires staff credential check (Check F)
- Standard tier applications require basic identity verification

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Always required  
   - Use: `inspect("P1", "A")`  
   - Verify applicant name matches credential  

2. **Inspect Check D (Platform payment authorization)**  
   - Required when settlement_channel is platform  
   - Use: `inspect("P1", "D")`  
   - Verify authorizing entity and signature  

3. **Inspect Check F (Onsite staff credentials)**  
   - Required when onsite_service is true  
   - Use: `inspect("P1", "F")`  
   - Validate staff employer and credential validity  

4. **Submit Report**  
   - Use: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  
   - Use `request_changes` if any check has defective findings  

## Cautions
- Always inspect Check A and F even if other checks fail
- Platform payment (settlement_channel: platform) affects authorization checks
- Defective materials require inspection but don't invalidate other checks
- Reserve one call for submit_report after completing all inspections

Current observations and environment feedback always override this skill.