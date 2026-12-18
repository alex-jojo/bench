# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations and policy constraints, then submit a review decision.

## Possible Strategies
1. Inspect mandatory checks A and B for entity identity and account ownership
2. Evaluate conditional checks based on settlement_channel, data_access, and onsite_service
3. Submit a report with findings and decision

## Retrieved Lessons
- Always inspect checks A and B for entity identity and account ownership
- Check D (Platform payment authorization) applies when settlement_channel is platform
- Check E (Data processing terms) applies when data_access is not none or onsite_service is true
- Check F (Onsite staff credentials) applies when onsite_service is true

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Use `inspect("P1", "A")` to verify applicant name matches credential  
   - Record finding and evidence ID from successful inspection  

2. **Inspect Check B (Account Ownership)**  
   - Use `inspect("P1", "B")` to verify entity ID match  
   - Record finding and evidence ID from successful inspection  

3. **Check Platform Payment Authorization (D)**  
   - Since `settlement_channel == "platform"`, inspect Check D  
   - Use `inspect("P1", "D")` to verify authorizing entity and signature  

4. **Check Data Processing Terms (E)**  
   - Since `onsite_service == true`, inspect Check E  
   - Use `inspect("P1", "E")` to confirm purpose limitations and access controls  

5. **Check Onsite Staff Credentials (F)**  
   - Since `onsite_service == true`, inspect Check F  
   - Use `inspect("P1", "F")` to validate staff credentials  

6. **Submit Report**  
   - Include findings for all applicable checks (A, B, D, E, F) with evidence IDs  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`  

## Cautions
- Mandatory checks A and B must always be inspected regardless of other attributes  
- Conditional checks depend on specific attribute combinations  
- Defective findings in conditional checks require `request_changes` but do not invalidate mandatory checks  
- Always use the current application ID ("P1") for inspections and submissions  

Current observations and environment feedback always override this skill.