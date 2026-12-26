# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting materials, compiling findings, and submitting a report with a decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- Check B (Account Ownership) applies when supplier_tier is premium
- Check D (Platform Payment Authorization) applies when settlement_channel is platform
- Check E (Data Processing Terms) applies when data_access is personal
- Each check depends on at most two attributes
- Complete all applicable checks regardless of findings

## Execution Checklist
1. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1", "B")`  
   - Verify account owner's entity ID matches applicant  
   - Evidence: M2  

2. **Check D (Platform Payment Authorization)**  
   - Inspect using `inspect("P1", "D")`  
   - Validate authorizing entity and signature verification  
   - Evidence: M4  

3. **Check E (Data Processing Terms)**  
   - Inspect using `inspect("P1", "E")`  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Evidence: M5  

4. **Submit Report**  
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`  
   - Include findings and evidence IDs from inspections  
   - Reserve final call for submission  

## Cautions
- Ensure checks are only applied when their attribute conditions are met
- Verify material handles match check requirements
- Complete all applicable checks regardless of findings
- Use `request_changes` if any findings are defective
- Reserve one call for submission

Current observations and environment feedback always override this skill.