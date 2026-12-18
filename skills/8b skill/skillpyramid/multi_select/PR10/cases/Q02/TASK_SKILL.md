# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting findings based on material validity.

## Possible Strategies
1. Determine applicable checks using attribute relationships from the supplier-application-check-applicability-rules
2. Inspect all applicable checks to gather findings and evidence
3. Submit report with findings and decision based on inspection results

## Retrieved Lessons
- Checks depend on up to two attributes (from supplier-application-check-applicability-rules)
- Premium tier requires account ownership verification (check B)
- Direct settlement requires document verification (check C)
- Data access type and tier determine data processing terms (check E)
- Onsite service status determines staff credential checks (check F)

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check B (Account Ownership): Required due to premium tier  
   - Check C (Direct Settlement Documents): Required due to direct channel  
   - Check E (Data Processing Terms): Required due to premium tier  

2. **Inspect Required Checks**  
   - Call `inspect("P1", "A")` to verify entity identity  
   - Call `inspect("P1", "B")` to verify account ownership  
   - Call `inspect("P1", "C")` to validate direct settlement documents  
   - Call `inspect("P1", "E")` to confirm data processing terms  

3. **Submit Report**  
   - Compile findings from inspections  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include evidence IDs from inspection results  

## Cautions
- Attribute combinations may vary between applications  
- Ensure checks are applied based on explicit attribute relationships  
- Do not assume check requirements based on attribute names alone  
- Complete all applicable checks even if defects are found  

Current observations and environment feedback always override this skill.