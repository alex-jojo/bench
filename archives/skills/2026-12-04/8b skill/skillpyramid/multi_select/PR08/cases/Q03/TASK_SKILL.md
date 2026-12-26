# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using attribute-based check applicability and submit compliant reports with findings and evidence IDs.

## Possible Strategies
1. Determine applicable checks based on (settlement_channel, data_access, onsite_service, supplier_tier) combinations
2. Inspect all applicable checks to gather findings and evidence IDs
3. Submit a report with findings and decision (approve/request_changes)

## Retrieved Lessons
- Use settlement-channel-check-applicability for C/D checks
- Premium tier requires checks A and B
- Personal data access requires check E
- Onsite service requires check F
- Platform channel requires check D

## Execution Checklist
1. **Check D (Platform Payment Authorization)**  
   - Inspect using `inspect("P1", "D")`  
   - Verify authorizing entity and signature verification (material handle M4)  

2. **Check E (Data Processing Terms)**  
   - Inspect using `inspect("P1", "E")`  
   - Confirm purpose limitations, access controls, and deletion terms (material handle M5)  

3. **Check F (Onsite Staff Credentials)**  
   - Inspect using `inspect("P1", "F")`  
   - Verify staff employer and credential validity (material handle M6)  

4. **Check A (Entity Identity)**  
   - Inspect using `inspect("P1", "A")`  
   - Compare applicant's name with credential (material handle M1)  

5. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1", "B")`  
   - Compare account owner's entity ID with applicant's (material handle M2)  

6. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Use findings from inspections for report content  

## Cautions
- Ensure checks are applied based on exactly two attributes as per policy
- Reserve one call for submission (12th call)
- Complete all applicable checks even if defects are found
- Verify material handles match check requirements (M1-M6)
- Avoid inspecting irrelevant checks to conserve budget

Current observations and environment feedback always override this skill.