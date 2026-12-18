# Supplier Application Review (R19)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically inspect supplier application checks A-F based on attribute interactions, prioritize mandatory checks, and submit findings with decision

## Possible Strategies
1. Execute always-required checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on attributes:
   - Check C (Direct Settlement Documents) if settlement_channel is direct
   - Check E (Data Processing Terms) if data_access is anonymous
   - Check F (Onsite Staff Credentials) if onsite_service is true
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Reuse mandatory checks A and B for entity verification (from multi-select-pr07-r19)
- Conditionally inspect checks based on attribute values (from multi-select-pr07-r12)
- Prioritize mandatory checks before conditional evaluations (from multi-select-pr07-r13)
- Use attribute-specific checks for settlement_channel and data_access (from multi-select-pr07-r05)

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using `inspect("P1", "A")`  
   - Verify applicant name matches credential  
   - Required for all applications  

2. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1", "B")`  
   - Compare applicant entity ID with account owner  
   - Required for all applications  

3. **Check C (Direct Settlement Documents)**  
   - Inspect using `inspect("P1", "C")`  
   - Validate document number, issuer verification, and validity  
   - Required when settlement_channel is direct  

4. **Check E (Data Processing Terms)**  
   - Inspect using `inspect("P1", "E")`  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Required when data_access is anonymous  

5. **Check F (Onsite Staff Credentials)**  
   - Inspect using `inspect("P1", "F")`  
   - Verify staff employer and credential validity  
   - Required when onsite_service is true  

6. **Submit Report**  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include all applicable checks with findings and evidence IDs  
   - Use "request_changes" if any check has defective findings  

## Cautions
- Always execute checks A and B first (mandatory)
- Conditional checks depend on specific attributes
- Continue with remaining checks even if defects are found
- Budget limits may affect inspection order
- Data_access: anonymous requires check E
- Settlement_channel: direct requires check C
- Onsite_service: false means check F is not required

Current observations and environment feedback always override this skill.