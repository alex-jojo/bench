# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications for review checks (A–F) based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Submit a report with findings and decision.

## Possible Strategies
1. Use check-applicability-rules to map checks to attributes.
2. Inspect applicable checks in any order.
3. Submit findings and decision based on inspection results.

## Retrieved Lessons
- Always apply checks A and B regardless of attributes.
- Check C applies when settlement_channel is direct; Check D applies when settlement_channel is platform.
- Check E applies only when data_access is not "none".
- Check F applies only when onsite_service is true.

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Check if applicant's name matches credential.  
   - Use `inspect("P1", "A")`.

2. **Inspect Check B (Account ownership)**  
   - Compare account owner's entity ID with applicant's.  
   - Use `inspect("P1", "B")`.

3. **Inspect Check C (Direct settlement documents)**  
   - Verify document number, issuer verification, and validity.  
   - Use `inspect("P1", "C")`.

4. **Inspect Check F (Onsite staff credentials)**  
   - Confirm staff member's employer and credential validity.  
   - Use `inspect("P1", "F")`.

5. **Submit Report**  
   - Compile findings from all applicable checks.  
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.

## Cautions
- Only apply checks based on attribute conditions (e.g., Check E requires data_access ≠ "none").  
- Ensure checks are inspected even if defects are found.  
- Use `inspect` only for applicable checks; avoid redundant calls.  
- Final decision depends on whether any check's finding is inconsistent.  

Current observations and environment feedback always override this skill.