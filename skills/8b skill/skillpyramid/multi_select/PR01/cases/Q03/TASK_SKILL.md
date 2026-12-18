# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) based on public attributes, inspecting required materials, and submitting a report with approval or request_changes decision.

## Possible Strategies
1. Determine applicable checks using attribute interactions
2. Inspect required materials for each applicable check
3. Collect findings and evidence IDs
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- Use attribute interactions to determine check requirements (settlement_channel, data_access, supplier_tier, onsite_service)
- Always inspect checks A and F
- Inspect checks D, E when conditions are met
- Check B may require special handling based on tier/data access

## Execution Checklist
1. **Check A (Entity Identity)**: Always required  
   - Call: `inspect("P1", "A")`  
   - Verify: `finding: "consistent"`  

2. **Check F (Onsite Staff Credentials)**: Required since `onsite_service == true`  
   - Call: `inspect("P1", "F")`  
   - Verify: `finding: "consistent"`  

3. **Check E (Data Processing Terms)**: Required since `data_access == "personal"`  
   - Call: `inspect("P1", "E")`  
   - Verify: `finding: "consistent"`  

4. **Check D (Platform Payment Authorization)**: Required since `settlement_channel == "platform"`  
   - Call: `inspect("P1", "D")`  
   - Verify: `finding: "consistent"`  

5. **Check B (Account Ownership)**: Not required since `supplier_tier == "premium"` and `data_access == "personal"`  
   - Skip inspection  

6. **Check C (Direct Settlement Documents)**: Not required since `settlement_channel == "platform"`  
   - Skip inspection  

7. **Submit Report**: After inspecting all applicable checks  
   - Call: `submit_report("P1", {checks: [...], decision: "approve"})`  

## Cautions
- Always verify findings from inspect calls before submission
- Use `request_changes` if any findings are defective
- Ensure all applicable checks are included in the report
- Budget constraints may limit the number of inspections

Current observations and environment feedback always override this skill.