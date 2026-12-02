# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks are required for a supplier application by evaluating attribute pairs, following a fixed policy of Boolean functions based on up to two attributes per check.

## Possible Strategies
1. Evaluate the five public attributes: settlement_region (domestic/overseas), settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), supplier_tier (standard/premium)
2. Select applicable checks based on attribute pairs:
   - Check F (Onsite Staff Credentials) → onsite_service == true
   - Check B (Account Ownership) → supplier_tier == standard
   - Check E (Data Processing Terms) → data_access == personal
   - Check C (Direct Settlement Documents) → settlement_channel == direct
   - Check A (Entity Identity) → always required
3. Execute inspections and generate a final decision

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check F applies when onsite_service is true (current profile: true)
  - Check B applies when supplier_tier is standard (current profile: standard)
  - Check E applies when data_access is personal (current profile: personal)
  - Check C applies when settlement_channel is direct (current profile: direct)
  - Check A is always required
- **Inspection Order**: Inspect checks in the order F → B → E → C → A to maximize budget efficiency
- **Defect Handling**: Continue inspecting all applicable checks even after finding defects

## Execution Checklist
1. **Inspect Check F (Onsite Staff Credentials)**:
   - Verify staff member's employer and credential validity
   - Use `inspect("P1", "F")`
2. **Inspect Check B (Account Ownership)**:
   - Compare account owner's entity ID with applicant's
   - Use `inspect("P1", "B")`
3. **Inspect Check E (Data Processing Terms)**:
   - Check purpose limitations, access controls, and deletion terms
   - Use `inspect("P1", "E")`
4. **Inspect Check C (Direct Settlement Documents)**:
   - Verify document number, issuer verification, and validity
   - Use `inspect("P1", "C")`
5. **Inspect Check A (Entity Identity)**:
   - Compare applicant's name with credential
   - Use `inspect("P1", "A")`
6. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- **Attribute Dependencies**: Each check depends on at most two attributes
- **Defect Handling**: Continue inspecting all checks even after finding defects
- **Budget Constraints**: Reserve one call for submit_report (12 total calls allowed)
- **Material Validity**: Confirm findings before final decision

Current observations and environment feedback always override this skill.