# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating required checks based on attribute combinations and submit a decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Document findings and evidence IDs
4. Submit comprehensive review report

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable when settlement_region is domestic or overseas (observed in historical records)
- **Check B (Account Ownership)**: Applicable when onsite_service is true or supplier_tier is standard
- **Check E (Data Processing Terms)**: Applicable when data_access is personal or supplier_tier is standard
- **Check F (Onsite Staff Credentials)**: Applicable when onsite_service is true
- **Check C (Direct Settlement Documents)**: Only applicable when settlement_channel is direct (not applicable here)
- **Check D (Platform Payment Authorization)**: Applicable when settlement_channel is platform (observed in historical records)

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Call: `inspect("P1", "A")`  
   - Applicability: settlement_region is domestic  
   - Expected finding: "consistent"  

2. **Check B (Account Ownership)**  
   - Call: `inspect("P1", "B")`  
   - Applicability: onsite_service is true and supplier_tier is standard  
   - Expected finding: "consistent"  

3. **Check E (Data Processing Terms)**  
   - Call: `inspect("P1", "E")`  
   - Applicability: supplier_tier is standard  
   - Expected finding: "consistent"  

4. **Check F (Onsite Staff Credentials)**  
   - Call: `inspect("P1", "F")`  
   - Applicability: onsite_service is true  
   - Expected finding: "consistent"  

5. **Check D (Platform Payment Authorization)**  
   - Call: `inspect("P1", "D")`  
   - Applicability: settlement_channel is platform  
   - Expected finding: "consistent"  

6. **Submit Report**  
   - Call: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
         {"check_id": "E", "finding": "consistent", "evidence_id": "M5"},  
         {"check_id": "F", "finding": "consistent", "evidence_id": "M6"},  
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"}  
       ],  
       "decision": "approve"  
     })`  

## Cautions
- Ensure checks are only applied when attribute conditions are met
- Verify findings from inspect calls before submitting
- Complete all applicable checks even if a material defect is found
- Reserve one call to finish the submission