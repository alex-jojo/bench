# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications using attribute-based conditions and reusable components. Ensure all required checks are inspected and submit a final decision based on findings.

## Possible Strategies
1. Always execute Check A (Entity Identity) first as a mandatory prerequisite.
2. Apply conditional checks based on attribute values:
   - Check D (Platform Payment Authorization) if settlement_channel is platform
   - Check E (Data Processing Terms) if data_access is not none
   - Check F (Onsite Staff Credentials) if onsite_service is true
3. Inspect all applicable checks in any order while preserving tool_call_budget.
4. Submit report with findings and decision based on inspection results.

## Retrieved Lessons
- Check A is always required regardless of attributes.
- Check D applies when settlement_channel is platform.
- Check E applies when data_access is anonymous or personal.
- Check F applies when onsite_service is true.
- Check B (Account Ownership) may apply if settlement_region is overseas, but no entity ID information is provided in the current profile.

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Action: `inspect("P1", "A")`  
   - Condition: Always required  
   - Expected Outcome: Verify applicant name matches credential  

2. **Check D (Platform Payment Authorization)**  
   - Action: `inspect("P1", "D")`  
   - Condition: settlement_channel == "platform"  
   - Expected Outcome: Validate authorizing entity and signature  

3. **Check E (Data Processing Terms)**  
   - Action: `inspect("P1", "E")`  
   - Condition: data_access == "anonymous"  
   - Expected Outcome: Confirm purpose limitations, access controls, and deletion terms  

4. **Check F (Onsite Staff Credentials)**  
   - Action: `inspect("P1", "F")`  
   - Condition: onsite_service == true  
   - Expected Outcome: Verify staff employer and credential validity  

5. **Submit Report**  
   - Action: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Condition: All applicable checks inspected  
   - Expected Outcome: Final decision based on findings  

## Cautions
- Always execute Check A before other checks.  
- Check B (Account Ownership) may require entity ID information not provided in the current profile.  
- Tool_call_budget limits inspections; prioritize critical checks first.  
- Defective findings in any applicable check require request_changes.  
- Current profile attributes (settlement_region: overseas) may trigger Check B if entity ID data were available.  
Current observations and environment feedback always override this skill.