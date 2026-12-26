# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks using attribute-based applicability rules and submit findings with evidence IDs. The skill handles entity identity verification, account ownership checks, settlement document validation, platform authorization, data processing terms, and onsite service validation for standard-tier suppliers.

## Possible Strategies
1. Inspect required checks based on application attributes:
   - Always inspect Check A (Entity Identity) and Check B (Account Ownership)
   - Inspect Check C (Direct Settlement Documents) when settlement_channel is direct
   - Inspect Check D (Platform Authorization) when settlement_region is overseas
   - Inspect Check E (Data Terms) when data_access is personal
   - Inspect Check F (Onsite Credentials) only if onsite_service is true

2. Use atomic validation for entity identity (Check A) and reuse verification patterns from retrieved skills

3. Collect findings from all applicable checks and submit report with decision

## Retrieved Lessons
- Check A and F use atomic identity verification (from multi-select-pr09-r11)
- Check C depends on settlement_channel (from multi-select-pr09-r04)
- Check D applies to overseas settlements (from multi-select-pr09-r07)
- Check E requires personal data access (from multi-select-pr09-r11)
- Check B is always required (from multi-select-pr09-r01)

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Required: Always  
   - Action: inspect("P1", "A")  
   - Verify: Applicant name matches credential  

2. **Check B (Account Ownership)**  
   - Required: Always  
   - Action: inspect("P1", "B")  
   - Verify: Account owner's entity ID matches applicant  

3. **Check C (Direct Settlement Documents)**  
   - Required: settlement_channel == "direct"  
   - Action: inspect("P1", "C")  
   - Verify: Document number, issuer verification, and validity on application date  

4. **Check D (Platform Payment Authorization)**  
   - Required: settlement_region == "overseas"  
   - Action: inspect("P1", "D")  
   - Verify: Authorizing entity and signature verification  

5. **Check E (Data Processing Terms)**  
   - Required: data_access == "personal"  
   - Action: inspect("P1", "E")  
   - Verify: Purpose limitations, access controls, and deletion terms  

6. **Check F (Onsite Staff Credentials)**  
   - Required: onsite_service == true  
   - Action: skip (onsite_service is false)  

7. **Submit Report**  
   - Action: submit_report("P1", {checks: [...], decision: "approve/request_changes"})  
   - Use: request_changes if any finding is defective  

## Cautions
- Always inspect Check A and B even if other checks fail
- Check D applies to overseas settlements (current application has settlement_region: overseas)
- Check E is required for personal data access (current application has data_access: personal)
- Reserve final call for submit_report after completing all inspections
- Handle defective findings from any check with request_changes

Current observations and environment feedback always override this skill.