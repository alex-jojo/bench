# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform a supplier application review by identifying applicable checks (A-F) based on application attributes, inspecting required materials, and submitting a decision with findings and evidence IDs.

## Possible Strategies
1. Inspect mandatory checks A (entity identity) and B (account ownership) first
2. Evaluate conditional checks based on settlement_channel, data_access, and onsite_service
3. Submit report with findings and decision after inspecting all applicable checks

## Retrieved Lessons
- Always-required checks A and B must be inspected first
- Check D (Platform payment authorization) applies when settlement_channel is platform
- Check E (Data processing terms) applies when data_access is anonymous
- Check F (Onsite staff credentials) applies when onsite_service is true
- Defective findings in conditional checks require request_changes but do not invalidate mandatory checks

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Use `inspect("P1", "A")` to compare applicant's name with credential  
   - Record finding and evidence_id from inspection  

2. **Inspect Check B (Account Ownership)**  
   - Use `inspect("P1", "B")` to compare entity IDs  
   - Record finding and evidence_id from inspection  

3. **Inspect Check D (Platform Payment Authorization)**  
   - Required since settlement_channel is platform  
   - Use `inspect("P1", "D")` to verify authorizing entity and signature  

4. **Inspect Check E (Data Processing Terms)**  
   - Required since data_access is anonymous  
   - Use `inspect("P1", "E")` to confirm purpose limitations and access controls  

5. **Inspect Check F (Onsite Staff Credentials)**  
   - Required since onsite_service is true  
   - Use `inspect("P1", "F")` to validate staff credentials  

6. **Submit Report**  
   - Compile findings from all applicable checks  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include evidence_ids from successful inspections  

## Cautions
- Mandatory checks A and B must be inspected regardless of other attributes
- Attribute combinations may affect multiple checks (e.g., platform channel triggers D, anonymous data access triggers E)
- Policy rules override intuitive assumptions about check requirements
- Defective findings in conditional checks (D/E/F) require request_changes but do not invalidate mandatory checks

Current observations and environment feedback always override this skill.