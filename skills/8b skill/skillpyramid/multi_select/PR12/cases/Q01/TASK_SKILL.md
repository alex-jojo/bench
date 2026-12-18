# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting findings with a decision.

## Possible Strategies
1. Identify applicable checks using attribute relationships
2. Inspect all applicable checks to gather evidence
3. Evaluate findings to decide approval or changes
4. Submit comprehensive review report

## Retrieved Lessons
- Check E (Data processing terms) applies when data_access is anonymous (R15)
- Check B (Account ownership) applies when supplier_tier is standard (R16)
- Check F (Onsite staff credentials) applies when onsite_service is true (R15)
- Checks C/D are inapplicable when settlement_region is overseas (R18)
- Always inspect all applicable checks regardless of defects

## Execution Checklist
1. **Check B (Account ownership)**  
   - Inspect with `inspect("P1", "B")`  
   - Verify entity ID match using material handle M2  
   - Finding: consistent (if match) or account_owner_mismatch  

2. **Check E (Data processing terms)**  
   - Inspect with `inspect("P1", "E")`  
   - Confirm purpose limitations, access controls, and deletion terms using M5  
   - Finding: consistent (if all terms present) or data_terms_missing  

3. **Check F (Onsite staff credentials)**  
   - Inspect with `inspect("P1", "F")`  
   - Validate staff credentials using M6  
   - Finding: consistent or onsite_qualification_invalid  

4. **Submit Report**  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include evidence IDs from inspections  
   - Reserve final call for submission  

## Cautions
- Conflicting rules for Check F (onsite_service=true): prioritize R15 evidence over R18  
- Ensure all applicable checks are inspected even if defects are found  
- Watch tool_call_budget (12 calls max, reserve 1 for submission)  
- Use findings from inspect calls for report accuracy  

Current observations and environment feedback always override this skill.