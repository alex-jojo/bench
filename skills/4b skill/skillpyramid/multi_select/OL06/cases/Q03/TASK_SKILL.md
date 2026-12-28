# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select catalog sections for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. **Evaluate each catalog entry against the five facts and policy guidelines** to determine applicability.
2. **Check for explicit requirements** in the policy and facts.
3. **Avoid assumptions** based on option names; strictly follow policy and facts.

## Retrieved Lessons
- **Equipment handover (d)** is required when company_equipment is true.
- **Onboarding contact (b)** is required for new hires.
- **Appointment (a)** may be required for scheduling the onboarding process, though policy does not explicitly confirm this.

## Execution Checklist
- **Check company_equipment**: If true, add **d (Equipment handover)**.
- **Check if employee is new**: Add **b (Onboarding contact)**.
- **Check if welcome letter is required**: Add **a (Appointment)** if implied by the task.
- **Verify other sections** against policy and facts; exclude untested or unsupported options.

## Cautions
- Do not assume section requirements based on option names.
- Strictly follow policy and facts; exclude untested or unsupported sections.
- The inclusion of sections like **a (Appointment)** may depend on implicit task requirements, not explicit policy.