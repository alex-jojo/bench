# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate supplier applications by inspecting applicable checks based on attribute combinations and submit a decision.

## Possible Strategies
1. Identify applicable checks using attribute conditions
2. Inspect each applicable check to gather findings and evidence
3. Submit a report with findings and decision based on policy

## Retrieved Lessons
- **Check A (Entity Identity)**: Required for premium-tier applications (retrieved from multi-select-pr03-r05 and r14)
- **Check B (Account Ownership)**: Required for premium-tier applications (retrieved from multi-select-pr03-r05 and r13)
- **Check C (Direct Settlement Documents)**: Required when settlement_channel is direct (retrieved from multi-select-pr03-r08)
- **Check F (Onsite Staff Credentials)**: Required when onsite_service is true (retrieved from multi-select-pr03-r14)

## Execution Checklist
1. **Check Applicability**: 
   - Inspect **Check A** (Entity Identity) for premium-tier applications
   - Inspect **Check B** (Account Ownership) for premium-tier applications
   - Inspect **Check C** (Direct Settlement Documents) for direct settlement_channel
   - Inspect **Check F** (Onsite Staff Credentials) for onsite_service=true

2. **Inspect Materials**:
   - Use `inspect("P1", "A")` with material handle M1
   - Use `inspect("P1", "B")` with material handle M2
   - Use `inspect("P1", "C")` with material handle M3
   - Use `inspect("P1", "F")` with material handle M6

3. **Submit Report**:
   - Include findings for all applicable checks
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any findings are defective

## Cautions
- Attribute conditions may vary between episodes
- Material quality affects findings but not applicability
- Policy conditions are fixed across all applications
- Some checks (D, E) may require additional data for full validation

Current observations and environment feedback always override this skill.