# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks using atomic validation for entity identity (Check A) and conditional onsite credential checks (Check F), while evaluating other checks based on attribute-specific rules.

## Possible Strategies
1. Inspect mandatory checks A (entity identity) and B (account ownership) first
2. Evaluate conditional checks D (platform authorization) based on settlement_channel
3. Verify all findings against material facts from inspections
4. Submit report with decision after completing all inspections

## Retrieved Lessons
- Always inspect Check A for entity identity verification
- Check B is required for all applications
- Check D applies when settlement_channel is platform
- Check F is skipped when onsite_service is false

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using `inspect("P1", "A")`  
   - Verify applicant name matches credential  
   - Required: Always  

2. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1", "B")`  
   - Compare account owner's entity ID with applicant  
   - Required: Always  

3. **Check D (Platform Payment Authorization)**  
   - Inspect using `inspect("P1", "D")`  
   - Verify authorizing entity and signature record  
   - Required: When settlement_channel is platform  

4. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  
   - Reserve final call for submission  

## Cautions
- Complete all inspections even if defects are found
- Ensure checks follow attribute-based applicability rules
- Use exact finding labels from inspection results
- Do not inspect checks outside defined applicability conditions

Current observations and environment feedback always override this skill.