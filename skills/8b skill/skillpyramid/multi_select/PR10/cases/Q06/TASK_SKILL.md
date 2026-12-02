# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier Application Compliance Review to determine applicable checks based on attribute combinations and submit a compliant review report.

## Possible Strategies
1. Identify applicable checks using attribute relationships
2. Inspect required documentation for material consistency
3. Compile findings into a structured report
4. Submit final decision based on findings

## Retrieved Lessons
- Check C (Direct settlement documents) only applies when settlement_channel is "direct" (retrieved from multi-select-pr10-r03)
- Check D (Platform payment authorization) applies when settlement_channel is "platform" (inferred from multi-select-pr10-r19)
- Check E (Data processing terms) applies when supplier_tier is "standard" (from multi-select-pr10-r09)
- Check B (Account ownership) applies when supplier_tier is "standard" (from multi-select-pr10-r19)

## Execution Checklist
1. **Check B (Account ownership)**  
   - Inspect application_id=P1, check_id=B  
   - Verify account owner's entity ID matches applicant (material_handle=M2)  

2. **Check D (Platform payment authorization)**  
   - Inspect application_id=P1, check_id=D  
   - Validate authorizing entity and signature verification (material_handle=M4)  

3. **Check E (Data processing terms)**  
   - Inspect application_id=P1, check_id=E  
   - Confirm purpose limitations, access controls, and deletion terms (material_handle=M5)  

4. **Submit Report**  
   - Include findings from checks B, D, and E  
   - Decision: approve if all findings are consistent, request_changes if defective  

## Cautions
- Attribute combinations may affect check applicability
- Ensure checks are only performed when their conditions are met
- Maintain 12 tool call budget for inspections and submission

Current observations and environment feedback always override this skill.