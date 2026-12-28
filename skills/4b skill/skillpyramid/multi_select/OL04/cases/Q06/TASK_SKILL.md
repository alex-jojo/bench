# Onboarding Remote Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order when the employee is normally remote.

## Possible Strategies
- Check the `normally_remote` flag to determine sections related to remote work.
- Identify sections dependent on the `normally_remote` fact and other relevant flags.
- Verify that sections align with the employee's remote status and onboarding needs.

## Retrieved Lessons
- **Remote access (f)** is required when `normally_remote` is true.
- **Onboarding contact (b)** is necessary for onboarding processes regardless of remote status.
- Avoid assuming requirements based on section names; strictly follow fact-based dependencies.

## Execution Checklist
- **Add section "b" (Onboarding contact)**: Required for onboarding processes.
- **Add section "f" (Remote access)**: Required due to `normally_remote = true`.
- **Do not add other sections**: Ensure no extra or duplicate sections are included.

## Cautions
- Do not assume sections are required based on their names; rely on fact-based dependencies.
- Verify that all added sections are explicitly required by the policy and facts.
- Avoid including untested or irrelevant sections like "a" (Appointment) unless explicitly supported by facts.