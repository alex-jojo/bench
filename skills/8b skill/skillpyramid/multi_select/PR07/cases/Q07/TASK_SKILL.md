# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting a report with approval or request changes decision.

## Possible Strategies
1. Execute mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on attributes:
   - Check C (Direct Settlement Documents) if settlement_channel is "direct"
   - Check F (Onsite Staff Credentials) if onsite_service is "true"
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always execute checks A and B first for entity verification
- Conditional checks depend on specific attributes (settlement_channel, onsite_service)
- Use material_handles from initial observation for evidence IDs
- Decision depends on any defective findings from inspections

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Action: `inspect("P1", "A")`  
   - Condition: Compare applicant's name with credential (material_handle M1)  
   - Expected Finding: "consistent" or "subject_identity_mismatch"

2. **Check B (Account Ownership)**  
   - Action: `inspect("P1", "B")`  
   - Condition: Compare entity ID with account owner (material_handle M2)  
   - Expected Finding: "consistent" or "account_owner_mismatch"

3. **Check C (Direct Settlement Documents)**  
   - Action: `inspect("P1", "C")`  
   - Condition: settlement_channel is "direct" (profile attribute)  
   - Expected Finding: "consistent" or "direct_settlement_material_invalid"

4. **Check F (Onsite Staff Credentials)**  
   - Action: `inspect("P1", "F")`  
   - Condition: onsite_service is "true" (profile attribute)  
   - Expected Finding: "consistent" or "onsite_qualification_invalid"

5. **Submit Report**  
   - Action: `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`  
   - Condition: Include all applicable checks with findings and evidence IDs  
   - Decision Rule: "approve" if all checks pass, else "request_changes"

## Cautions
- Attribute-based check applicability must be strictly followed
- Tool call budget limitations require efficient check selection
- Findings must match actual inspection results
- Decision depends on any defective findings from mandatory checks (A/B) or conditional checks (C/F)

Current observations and environment feedback always override this skill.