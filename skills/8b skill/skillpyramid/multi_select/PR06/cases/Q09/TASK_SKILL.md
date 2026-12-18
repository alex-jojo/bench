# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting a compliance report with findings and decision.

## Possible Strategies
1. Execute mandatory checks (A and B) for all applications
2. Inspect conditional checks (C, D, E, F) based on application attributes
3. Submit report with findings from all applicable checks

## Retrieved Lessons
- Always execute checks A (Entity Identity) and B (Account Ownership) regardless of other attributes
- Check C (Direct Settlement Documents) is applicable only when settlement_channel is direct
- Check D (Platform Payment Authorization) is applicable when settlement_channel is platform
- Check E (Data Processing Terms) is applicable when data_access is personal
- Check F (Onsite Staff Credentials) is applicable only when onsite_service is true

## Execution Checklist
1. **Mandatory Checks**:
   - Inspect **A** (Entity Identity) - Verify applicant name matches credential
   - Inspect **B** (Account Ownership) - Verify applicant ID matches account owner ID

2. **Conditional Checks**:
   - Since settlement_channel is platform → Inspect **D** (Platform Payment Authorization)
   - Since data_access is personal → Inspect **E** (Data Processing Terms)
   - Since onsite_service is false → Skip **F** (Onsite Staff Credentials)
   - Since settlement_channel is not direct → Skip **C** (Direct Settlement Documents)

3. **Report Submission**:
   - Compile findings from all inspected checks
   - Use `request_changes` if any finding is defective
   - Complete all applicable checks even after defects are found

## Cautions
- Ensure all checks are inspected even after finding defects
- Verify findings match inspection evidence and application attributes
- Do not assume check applicability based on attribute names alone
- Reserve one call to submit the final report

Current observations and environment feedback always override this skill.