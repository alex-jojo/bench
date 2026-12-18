# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply review checks to supplier applications using attribute-based applicability rules and fixed policy constraints.

## Possible Strategies
1. Execute mandatory entity verification checks (A and B) first
2. Inspect platform payment authorization (D) due to platform settlement channel
3. Check data processing terms (E) for personal data access
4. Verify onsite staff credentials (F) for true onsite service
5. Aggregate findings and submit report with decision

## Retrieved Lessons
- Entity verification checks (A/B) are always required regardless of attributes
- Platform payment authorization (D) is required when settlement_channel is platform
- Data processing terms (E) apply when data_access is personal
- Onsite staff credentials (F) are required when onsite_service is true
- No direct settlement documents (C) needed for platform channel

## Execution Checklist
1. **Inspect Entity Identity (A)**  
   - Check applicant's name against credential  
   - Use: `inspect("P1", "A")`  
   - Required: Always  

2. **Inspect Account Ownership (B)**  
   - Compare account owner's entity ID with applicant's  
   - Use: `inspect("P1", "B")`  
   - Required: Always  

3. **Inspect Platform Authorization (D)**  
   - Verify authorizing entity and signature for platform payments  
   - Use: `inspect("P1", "D")`  
   - Triggered by: `settlement_channel == "platform"`  

4. **Inspect Data Terms (E)**  
   - Confirm purpose limitations, access controls, deletion terms  
   - Use: `inspect("P1", "E")`  
   - Triggered by: `data_access == "personal"`  

5. **Inspect Onsite Credentials (F)**  
   - Validate staff employer and credential validity  
   - Use: `inspect("P1", "F")`  
   - Triggered by: `onsite_service == true`  

6. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs  
   - Use: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Required after: All inspections completed  

## Cautions
- Entity checks (A/B) have no attribute dependencies
- Platform authorization (D) is required for platform settlements
- Data terms (E) only apply to personal data access
- Onsite checks (F) depend on service type
- Always inspect all applicable checks before submission
- Defective findings require request_changes decision

Current observations and environment feedback always override this skill.