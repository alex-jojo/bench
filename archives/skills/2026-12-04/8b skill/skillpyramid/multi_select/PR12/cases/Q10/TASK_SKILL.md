# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required checks, compile findings, and submit reports with appropriate decisions.

## Possible Strategies
1. Inspect checks based on attribute combinations:
   - Always inspect checks A and B
   - Inspect check C if settlement_channel is direct
   - Inspect check E if data_access is personal
   - Inspect check F if onsite_service is true
2. Use findings from inspections to determine approval or changes
3. Complete all applicable checks even after defects are found

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check C applies to direct settlements (current profile: direct)
  - Check E applies to personal data access (current profile: personal)
  - Check F applies to onsite service (current profile: true)
  - Checks A and B are always required
- **Policy Constraints**: 
  - Each check depends on at most two attributes
  - Defective material does not invalidate applicability rules
  - Budget limit: 12 tool calls (including submission)

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Verify applicant's name matches credential  
   - Use material handle: M1  
   - Expected finding: consistent  

2. **Inspect Check B (Account ownership)**  
   - Compare account owner's entity ID with applicant's  
   - Use material handle: M2  
   - Expected finding: consistent  

3. **Inspect Check C (Direct settlement documents)**  
   - Validate document number, issuer verification, and validity  
   - Use material handle: M3  
   - Expected finding: consistent  

4. **Inspect Check E (Data processing terms)**  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Use material handle: M5  
   - Expected finding: consistent  

5. **Inspect Check F (Onsite staff credentials)**  
   - Verify staff employer and credential validity  
   - Use material handle: M6  
   - Expected finding: consistent  

6. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs  
   - Decision: approve (if all findings are consistent)  
   - Reserve one call for submission  

## Cautions
- Ensure checks are evaluated based on exact attribute combinations
- Avoid including non-applicable checks (e.g., Check D for direct settlements)
- Verify findings against material evidence
- Complete all checks even if defects are found
- Monitor tool call budget (12 calls max)

Current observations and environment feedback always override this skill.