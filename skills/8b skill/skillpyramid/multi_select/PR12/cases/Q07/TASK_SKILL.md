# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting materials, and submitting compliant reports with findings and decisions.

## Possible Strategies
1. Determine applicable checks using attribute interactions
2. Inspect required materials for each applicable check
3. Compile findings with evidence IDs
4. Submit report with decision based on findings

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel is direct (observed in R08)
- Check F (Onsite staff credentials) applies when onsite_service is true (observed in R15)
- Check A (Entity identity) may apply to standard tier (observed in R08)
- Check B (Account ownership) may apply to standard tier (observed in R16)
- Check E (Data processing terms) applies when data_access is personal/anonymous (observed in R07/R15)
- Policy requires checking all applicable checks regardless of defects

## Execution Checklist
1. **Check C (Direct settlement documents)**  
   - Applicable: settlement_channel == "direct" (true)  
   - Action: inspect("P1", "C")  
   - Expected finding: direct_settlement_material_invalid (if defective)  

2. **Check F (Onsite staff credentials)**  
   - Applicable: onsite_service == true (true)  
   - Action: inspect("P1", "F")  
   - Expected finding: onsite_qualification_invalid (if defective)  

3. **Check A (Entity identity)**  
   - Applicable: supplier_tier == "standard" (observed in R08)  
   - Action: inspect("P1", "A")  
   - Expected finding: consistent (if valid)  

4. **Check B (Account ownership)**  
   - Applicable: supplier_tier == "standard" (observed in R16)  
   - Action: inspect("P1", "B")  
   - Expected finding: consistent (if valid)  

5. **Check E (Data processing terms)**  
   - Applicable: data_access == "none" (observed in R16)  
   - Action: inspect("P1", "E")  
   - Expected finding: data_terms_missing (if defective)  

6. **Submit Report**  
   - Action: submit_report("P1", {checks: [all applicable checks with findings], decision: "approve/request_changes"})  
   - Reserve one call for submission  

## Cautions
- Attribute combinations may affect check requirements (e.g., Check A/B may apply to standard tier)
- Policy may override intuitive expectations (e.g., Check F applies to onsite_service = true)
- Ensure all applicable checks are completed regardless of defects
- Verify findings against material evidence (e.g., check E requires purpose limitations/access controls)

Current observations and environment feedback always override this skill.