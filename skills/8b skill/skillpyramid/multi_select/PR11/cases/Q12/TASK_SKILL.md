# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks (A-F) for supplier applications based on public attributes, execute required inspections, and submit a compliant report with approve/request_changes decision.

## Possible Strategies
1. Analyze application attributes to determine check applicability
2. Execute inspections for applicable checks using inspect tool
3. Compile findings and submit report with decision

## Retrieved Lessons
- Use public attributes to determine check applicability according to fixed policy
- Always verify findings against actual material evidence
- Some checks may require material inspection even if attributes suggest applicability

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using `inspect("P1", "A")`  
   - Required always (no attribute dependency)  
   - Verify applicant name matches credential  

2. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1", "B")`  
   - Required always (policy mandate)  
   - Verify account owner's entity ID matches applicant  

3. **Check D (Platform Payment Authorization)**  
   - Inspect using `inspect("P1", "D")`  
   - Required because settlement_channel is "platform"  
   - Verify authorizing entity and signature verification  

4. **Check F (Onsite Staff Credentials)**  
   - Inspect using `inspect("P1", "F")`  
   - Required because onsite_service is true  
   - Verify staff member's employer and credential validity  

5. **Submit Report**  
   - After inspecting all applicable checks  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  

## Cautions
- Policy conditions may differ from surface-level attribute relationships
- Always verify findings against actual material evidence
- Complete all applicable checks even if material defects are found
- Use exact check IDs and finding codes from the tool's enum list

Current observations and environment feedback always override this skill.