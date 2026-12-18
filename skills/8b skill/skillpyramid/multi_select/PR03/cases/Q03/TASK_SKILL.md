# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting attribute-dependent checks, compiling findings, and submitting a decision based on policy rules.

## Possible Strategies
1. Inspect Check A (Entity Identity) unconditionally
2. Inspect conditional checks based on attributes:
   - Check B (Account Ownership) if supplier_tier is premium
   - Check E (Data Processing Terms) if data_access is personal
   - Check F (Onsite Staff Credentials) if onsite_service is true
   - Check D (Platform Payment Authorization) if settlement_channel is platform
3. Submit report with findings and decision

## Retrieved Lessons
- Always execute Check A first (multi-select-pr03-r17)
- Premium tier requires Check B (multi-select-pr03-r04)
- Personal data access requires Check E (multi-select-pr03-r19)
- Onsite service requires Check F (multi-select-pr03-r12)
- Platform settlement channel requires Check D (multi-select-pr03-r07)

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Action: `inspect("P1", "A")`  
   - Condition: Always required  
   - Expected Finding: `consistent`  

2. **Check B (Account Ownership)**  
   - Action: `inspect("P1", "B")`  
   - Condition: supplier_tier is premium  
   - Expected Finding: `consistent`  

3. **Check E (Data Processing Terms)**  
   - Action: `inspect("P1", "E")`  
   - Condition: data_access is personal  
   - Expected Finding: `consistent`  

4. **Check F (Onsite Staff Credentials)**  
   - Action: `inspect("P1", "F")`  
   - Condition: onsite_service is true  
   - Expected Finding: `consistent`  

5. **Check D (Platform Payment Authorization)**  
   - Action: `inspect("P1", "D")`  
   - Condition: settlement_channel is platform  
   - Expected Finding: `consistent`  

6. **Submit Report**  
   - Action: `submit_report("P1", {checks: [...], decision: "approve"})`  
   - Condition: All inspections complete  
   - Note: Use `request_changes` if any finding is defective  

## Cautions
- Check A must always be executed first
- Conditional checks depend strictly on attribute values
- Do not skip checks even if findings are consistent
- Reserve one call for submission

Current observations and environment feedback always override this skill.