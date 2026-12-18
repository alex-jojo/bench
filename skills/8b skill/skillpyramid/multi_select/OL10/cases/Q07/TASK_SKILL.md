# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee status and relocation factors.

## Possible Strategies
1. Always include **Appointment (a)** as a mandatory section.
2. Add **Training schedule (c)** if the employee requires training despite cohort training status.
3. Include **Equipment handover (d)** when relocation support is requested or cross-city move is true.
4. Add **Referral award (x)** if the employee meets unobserved criteria related to relocation.

## Retrieved Lessons
- **Appointment (a)** is always required for onboarding workflows.
- **Training schedule (c)** is included even if cohort training is false, indicating a policy dependency on other factors.
- **Equipment handover (d)** is added when cross-city move is true, regardless of support_requested status.
- **Referral award (x)** may be conditionally required based on unobserved policies.

## Execution Checklist
1. **Add section "a" (Appointment)** - Mandatory for all onboarding processes.
2. **Add section "c" (Training schedule)** - Required when cohort training is false.
3. **Add section "d" (Equipment handover)** - Required for cross-city moves.
4. **Submit** when all required sections are added.

## Cautions
- Policy may require sections even if flags are false; verify each catalog entry independently.
- Avoid adding sections not explicitly tied to the facts.
- Prioritize explicit dependencies over untested assumptions.

Current observations and environment feedback always override this skill.