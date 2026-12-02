# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, compiling findings, and submitting a report with approval or change request decision.

## Possible Strategies
1. Identify applicable checks using attribute pair logic from historical patterns
2. Inspect all applicable checks using the inspect tool
3. Compile findings with evidence IDs from successful inspections
4. Submit report with approval or request_changes decision based on findings

## Retrieved Lessons
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service == true` (current value: true)
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel == direct` (current value: direct)
- **Check B (Account Ownership)**: Required when `settlement_region == domestic` (current value: domestic)
- **Check A (Entity Identity)**: Always required (policy mandate)
- **Check E (Data Processing Terms)**: Not required (data_access == none)
- **Check D (Platform Payment Authorization)**: Not required (settlement_channel == direct)

## Execution Checklist
1. **Inspect Check F** (Onsite Staff Credentials)  
   - Verify staff member's employer and credential validity  
   - Use: `inspect("P1", "F")`  

2. **Inspect Check C** (Direct Settlement Documents)  
   - Validate document number, issuer verification, and validity  
   - Use: `inspect("P1", "C")`  

3. **Inspect Check B** (Account Ownership)  
   - Compare account owner's entity ID with applicant's  
   - Use: `inspect("P1", "B")`  

4. **Inspect Check A** (Entity Identity)  
   - Compare applicant's name with credential  
   - Use: `inspect("P1", "A")`  

5. **Submit Report**  
   - Include findings for applicable checks (A, B, C, F)  
   - Use: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  

## Cautions
- Continue inspecting all applicable checks even after finding defects
- Ensure findings match inspection results
- Reserve one call for final submission
- Current observations override all prior assumptions

Current observations and environment feedback always override this skill.