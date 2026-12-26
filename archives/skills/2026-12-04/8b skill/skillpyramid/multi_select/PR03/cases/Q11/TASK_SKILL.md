# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attribute combinations, inspecting materials, compiling findings, and submitting a decision with findings and evidence IDs.

## Possible Strategies
1. Determine applicable checks using attribute combinations from the application profile
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs from inspections
4. Submit final report with approval or change request based on findings

## Retrieved Lessons
- Check A (Entity Identity) is always required (from multi-select-pr03-r08)
- Check B (Account Ownership) is required when supplier_tier is standard (from multi-select-pr03-r08)
- Check C (Direct Settlement Documents) is required when settlement_channel is direct (from multi-select-pr03-r08)
- Check E (Data Processing Terms) is required when data_access is anonymous (from multi-select-pr03-r08)
- Check F (Onsite Staff Credentials) is required when onsite_service is true (from multi-select-pr03-r08)
- Check D (Platform Payment Authorization) is not applicable for direct settlements (from multi-select-pr03-r15)

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using `inspect("P1", "A")`  
   - Verify applicant's name matches credential  
   - Evidence ID: M1  

2. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1", "B")`  
   - Compare account owner's entity ID with applicant's  
   - Evidence ID: M2  

3. **Check C (Direct Settlement Documents)**  
   - Inspect using `inspect("P1", "C")`  
   - Validate document number, issuer verification, and validity  
   - Evidence ID: M3  

4. **Check E (Data Processing Terms)**  
   - Inspect using `inspect("P1", "E")`  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Evidence ID: M5  

5. **Submit Report**  
   - Use `submit_report("P1", {checks: [...], decision: "approve"})`  
   - Include findings from all applicable checks  
   - Decision: approve if all findings are consistent  

## Cautions
- Check D (Platform Payment Authorization) may require inspection if settlement_region is overseas, but current policy shows it's not applicable for direct settlements
- Always verify findings match exact enum values (consistent, subject_identity_mismatch, etc.)
- Reserve one call for submission to handle unexpected requirements
- Current tool call budget allows 12 calls, with 5 used for inspections and submission

Current observations and environment feedback always override this skill.