# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on public attributes, inspecting material evidence, and submitting compliant reports with correct decisions.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A-F)
2. Inspect all always-required checks (A, B) first
3. Inspect conditional checks based on attribute values
4. Complete all applicable checks regardless of findings
5. Submit findings with evidence IDs from successful inspections

## Retrieved Lessons
- Always inspect checks A (Entity Identity) and B (Account Ownership) first
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Checks C and D are mutually exclusive
- Data access "none" means Check E (Data Processing Terms) is not required
- Complete all applicable checks even after defects

## Execution Checklist
1. **Inspect Check A** (Entity Identity) using `inspect("P1", "A")`  
   - Verify applicant's name matches credential (material_handle: M1)
   
2. **Inspect Check B** (Account Ownership) using `inspect("P1", "B")`  
   - Compare account owner's entity ID with applicant (material_handle: M2)
   
3. **Inspect Check C** (Direct Settlement Documents) using `inspect("P1", "C")`  
   - Validate document number, issuer verification, and validity (material_handle: M3)
   
4. **Inspect Check F** (Onsite Staff Credentials) using `inspect("P1", "F")`  
   - Verify staff employer and credential validity (material_handle: M6)
   
5. **Submit Report** with findings and decision  
   - Include evidence IDs from successful inspections  
   - Use `request_changes` if any findings are defective  
   - Final call must be `submit_report("P1", {checks:[...], decision: "approve/request_changes"})`

## Cautions
- Attribute values may change between episodes; re-evaluate applicability
- Material evidence quality affects findings but not applicability
- Check order doesn't impact policy compliance
- Always inspect checks A and B regardless of attributes
- Complete all applicable checks even after defects

Current observations and environment feedback always override this skill.