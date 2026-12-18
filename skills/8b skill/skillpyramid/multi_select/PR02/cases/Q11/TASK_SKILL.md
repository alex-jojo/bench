# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision using the organization's fixed policy.

## Possible Strategies
1. Determine applicable checks using attribute relationships
2. Inspect each applicable check's material facts
3. Document findings and evidence IDs
4. Submit a decision based on inspection results

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable (retrieved from check-applicability-rules)
- **Check C (Direct Settlement Documents)**: Applicable when settlement_channel is direct (retrieved from check-applicability-rules)
- **Check B, D, E, F**: Not applicable based on current attributes (retrieved from check-applicability-rules)

## Execution Checklist
1. **Inspect Check A**  
   - Call: `inspect("P1", "A")`  
   - Verify: Applicant's name matches credential (finding: consistent/subject_identity_mismatch)  
   - Evidence: M1  

2. **Inspect Check C**  
   - Call: `inspect("P1", "C")`  
   - Verify: Document number, issuer verification, and validity on application date (finding: consistent/direct_settlement_material_invalid)  
   - Evidence: M3  

3. **Submit Report**  
   - Call: `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`  
   - Include: All applicable checks with findings and evidence IDs  
   - Decision:  
     - `approve` if all findings are consistent  
     - `request_changes` if any applicable finding is defective  

## Cautions
- Do not assume check requirements based on names alone  
- Policy may require checks based on non-obvious attribute interactions  
- Some checks may be conditionally required by tier or region parameters  
- Complete all applicable checks even if defects are found  

Current observations and environment feedback always override this skill.