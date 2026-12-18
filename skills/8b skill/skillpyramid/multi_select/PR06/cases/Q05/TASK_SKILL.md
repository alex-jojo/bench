# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Automate the review of supplier applications by determining applicable checks based on fixed policy rules, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. **Determine Applicability**: Use attribute-based rules to select checks (A, B, C, F are always or conditionally required).
2. **Inspect Required Checks**: Execute checks in any order, prioritizing mandatory checks (A/B) and attribute-dependent checks (C/F).
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any finding is defective.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Verify applicant name matches credential (material handle M1).
- **Check B (Account Ownership)**: Always required. Confirm account owner's entity ID matches applicant's (material handle M2).
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is `direct` (current value: direct). Inspect documents (material handle M3).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is `true` (current value: true). Verify staff credentials (material handle M6).

## Execution Checklist
1. **Inspect Check A**:  
   - Command: `inspect("P1", "A")`  
   - Expected Finding: `consistent` (entity name matches credential)  
   - Evidence ID: M1  

2. **Inspect Check B**:  
   - Command: `inspect("P1", "B")`  
   - Expected Finding: `consistent` (account owner matches applicant)  
   - Evidence ID: M2  

3. **Inspect Check C**:  
   - Command: `inspect("P1", "C")`  
   - Expected Finding: `consistent` (valid direct settlement documents)  
   - Evidence ID: M3  

4. **Inspect Check F**:  
   - Command: `inspect("P1", "F")`  
   - Expected Finding: `consistent` (valid onsite staff credentials)  
   - Evidence ID: M6  

5. **Submit Report**:  
   - Command: `submit_report("P1", {checks: [A, B, C, F], decision: "approve"})`  
   - Conditions: All findings must be `consistent`  

## Cautions
- **Mandatory Checks**: Always inspect A and B first, as they are foundational.  
- **Attribute Dependencies**: Check C and F depend on `settlement_channel` and `onsite_service`, respectively.  
- **Defective Findings**: If any check returns a defective finding (e.g., `subject_identity_mismatch`), use `request_changes` but complete all checks.  
- **Tool Budget**: Reserve one call for submission; avoid redundant inspections.  

Current observations and environment feedback always override this skill.