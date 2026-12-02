# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks based on attribute conditions, inspect applicable checks, and submit a report with findings and decisions.

## Possible Strategies
1. Inspect Check A (Entity identity) and Check B (Account ownership) as always required.
2. Inspect Check C (Direct settlement documents) if settlement_channel is direct.
3. Inspect Check D (Platform payment authorization) if settlement_region is overseas.
4. Submit findings after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity identity)**: Always required. Verify applicant name matches credential (reused atomic skill).
- **Check B (Account ownership)**: Always required. Compare entity IDs directly.
- **Check C (Direct settlement documents)**: Required if `settlement_channel == "direct"`.
- **Check D (Platform payment authorization)**: Required if `settlement_region == "overseas"`.
- **Check E (Data processing terms)**: Not applicable (data_access is "anonymous").
- **Check F (Onsite staff credentials)**: Not applicable (onsite_service is false).

## Execution Checklist
1. **Inspect Check A**  
   - Use `inspect("P1", "A")` to verify entity identity.  
   - Check if applicant name matches credential.  
   - Record finding (e.g., "consistent") and evidence ID.  

2. **Inspect Check B**  
   - Use `inspect("P1", "B")` to compare account owner's entity ID with applicant.  
   - Validate entity ID match.  
   - Record finding and evidence ID.  

3. **Inspect Check C**  
   - Use `inspect("P1", "C")` to verify direct settlement documents (document number, issuer, validity).  
   - Confirm validity on application date.  
   - Record finding and evidence ID.  

4. **Inspect Check D**  
   - Use `inspect("P1", "D")` to check platform authorization (authorizing entity, signature).  
   - Validate authorization records.  
   - Record finding and evidence ID.  

5. **Submit Report**  
   - Use `submit_report("P1", {checks: [A, B, C, D], decision: "approve/request_changes"})`.  
   - Include findings and evidence IDs from inspections.  
   - Reserve final call for submission.  

## Cautions
- Ensure all applicable checks are inspected even if one fails.  
- Check A and B are always required; do not skip.  
- Check C and D depend on `settlement_channel` and `settlement_region` attributes.  
- Use `request_changes` if any finding is defective.  
- Do not inspect irrelevant checks (e.g., E or F).  

Current observations and environment feedback always override this skill.