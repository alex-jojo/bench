# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required evidence, and submitting compliant reports while adhering to fixed policy constraints.

## Possible Strategies
1. Determine applicable checks using attribute relationships
2. Execute inspections within tool call budget
3. Compile findings into compliant report format
4. Make approval/request_changes decision based on results

## Retrieved Lessons
- From multi-select-pr03-r08: Check A (Entity Identity) is always required; Check B depends on supplier tier; Check E depends on data access; Check F depends on onsite service
- From multi-select-pr03-r15: Always inspect Check A unconditionally; Check B applies to standard tier; Check E applies to anonymous data access; Check F applies to onsite service
- From multi-select-pr03-r05: Check E requires data access and tier combination; Check D depends on settlement channel

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Use `inspect("P1", "A")` to verify applicant name matches credential  
   - Required always (no attribute dependency)  

2. **Inspect Check B (Account Ownership)**  
   - Use `inspect("P1", "B")` to compare account owner's entity ID  
   - Required when `supplier_tier = "standard"` (current value)  

3. **Inspect Check E (Data Processing Terms)**  
   - Use `inspect("P1", "E")` to verify purpose limitations, access controls, and deletion terms  
   - Required when `data_access = "anonymous"` (current value)  

4. **Inspect Check F (Onsite Staff Credentials)**  
   - Use `inspect("P1", "F")` to verify staff credentials and employer  
   - Required when `onsite_service = true` (current value)  

5. **Submit Report**  
   - Use `submit_report("P1", {checks: [A,B,E,F], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  
   - Use `request_changes` if any findings are defective  

## Cautions
- Check D (Platform Payment Authorization) may depend on unobserved attributes  
- Tool call budget limits require efficient inspection ordering  
- Fixed policy requires consistent evaluation across all applications  
- Some checks may have hidden dependency requirements  

Current observations and environment feedback always override this skill.