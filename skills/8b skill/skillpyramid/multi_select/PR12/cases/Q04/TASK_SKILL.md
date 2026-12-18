# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attribute combinations, inspecting materials, and submitting a decision based on policy requirements.

## Possible Strategies
1. Identify applicable checks using attribute combinations from the current profile
2. Inspect required materials for each applicable check
3. Aggregate findings and evidence IDs
4. Submit final report with approval or change request decision

## Retrieved Lessons
- **Check E (Data processing terms)** is required when `data_access = "personal"` (confirmed in R10/R15)
- **Check B (Account ownership)** may apply to both standard and premium tiers (observed in R16/R10)
- **Check C (Direct settlement documents)** is inapplicable when `settlement_region = "overseas"` (confirmed in R18)
- **Check F (Onsite staff credentials)** is inapplicable when `onsite_service = false` (observed in R15)
- **Check A (Entity identity)** may apply to standard tiers (observed in R16)

## Execution Checklist
1. **Check E (Data processing terms)**  
   - Applicable: `data_access = "personal"`  
   - Action: `inspect("P1", "E")`  
   - Expected finding: `consistent` (terms present)  

2. **Check B (Account ownership)**  
   - Applicable: `supplier_tier = "standard"` (observed in R16)  
   - Action: `inspect("P1", "B")`  
   - Expected finding: `consistent` (entity ID match)  

3. **Check C (Direct settlement documents)**  
   - Inapplicable: `settlement_region = "overseas"` (confirmed in R18)  
   - Action: Skip  

4. **Check D (Platform payment authorization)**  
   - Inapplicable: `settlement_channel = "direct"` (observed in R18)  
   - Action: Skip  

5. **Check F (Onsite staff credentials)**  
   - Inapplicable: `onsite_service = false` (observed in R15)  
   - Action: Skip  

6. **Final Submission**  
   - Action: `submit_report("P1", {checks: [...], decision: "approve"})`  
   - Condition: All applicable checks must be inspected and findings must be consistent  

## Cautions
- Policy may require checks based on attribute combinations not immediately obvious from names
- Attribute values may affect multiple checks simultaneously
- Material inspection outcomes may reveal defects requiring change requests
- Tool call budget must be managed carefully for multi-check inspections

Current observations and environment feedback always override this skill.