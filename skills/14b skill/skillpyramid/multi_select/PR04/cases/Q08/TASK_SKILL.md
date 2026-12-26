# Supplier Application Review Checklist  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review and approval decision based on inspection of six standardized checks  

## Possible Strategies  
1. Use `inspect` function for all six checks (A-F) in any order  
2. Evaluate findings against material consistency requirements  
3. Submit report with all applicable checks and final decision  

## Retrieved Lessons  
- **Check applicability** depends on combination of `settlement_region`, `settlement_channel`, `data_access`, `supplier_tier`, and `onsite_service` attributes  
- **Must inspect all checks** even if material defects are found  
- **Report must include all applicable checks** with their findings and evidence IDs  
- **Check D** applies when `settlement_channel == "platform"`  
- **Check E** applies when `data_access == "personal"`  
- **Check B** may apply when `supplier_tier == "premium"`  
- **Check A** is likely always required (no clear attribute dependency)  

## Execution Checklist  
1. Call `inspect(application_id="P1", check_id="A")` to verify entity identity (always required)  
2. Call `inspect(application_id="P1", check_id="B")` to verify account ownership (tentatively required for premium tier)  
3. Call `inspect(application_id="P1", check_id="C")` for direct settlement documents (likely inapplicable for platform channel)  
4. Call `inspect(application_id="P1", check_id="D")` for platform payment authorization (required for platform channel)  
5. Call `inspect(application_id="P1", check_id="E")` for data processing terms (required for personal data access)  
6. Call `inspect(application_id="P1", check_id="F")` for onsite staff credentials (inapplicable for onsite_service = false)  
7. Compile findings and evidence IDs from all inspections  
8. Submit report with decision:  
   - `approve` if all applicable checks are consistent  
   - `request_changes` if any defective findings (e.g., `data_terms_missing`, `platform_authorization_invalid`)  

## Cautions  
- **Do not assume check applicability** based on check name alone (e.g., Check D only applies to platform channel)  
- **Use exact check IDs (A-F)** and valid evidence IDs from inspections  
- **Reserve final call** for `submit_report`  
- **Use correct application_id "P1"** for all calls  
- **Include only applicable checks** in the report (even if inspections were performed)  
- **Do not infer rules** from material content (e.g., names, IDs) or other checks  

Current observations and environment feedback always override this skill.