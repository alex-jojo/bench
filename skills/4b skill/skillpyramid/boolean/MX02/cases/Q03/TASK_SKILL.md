# email-priority-assessment

## Purpose
This skill assesses the priority of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests. TASK_CLASS: Email Priority Classification HIGH_LEVEL_LOGIC: Evaluate the email against the three conditions (a, d, e) in order. If none are met, use the default. The conditions are: a (service failure), d (deadline), e (executive). The default is P3. SUBGOALS: Check if the email reports a service failure (a), states a deadline (d), or is from an executive (e). If none apply, default to P3. SUCCESS_CRITERIA: The final priority is determined by the first true condition (a, d, e) or the default (P3). RETRIEVED_LESSONS_TO_INTEGRATE: MX-mx02-h07 (deadline and executive role), MX-mx02-h10 (deadline priority), MX-mx02-h08 (service failure with no customer impact), MX-mx02-h20 (urgent request overrides other factors). CAUTIONS: Ensure the email's content is correctly parsed for all conditions. The sender's role and explicit urgent requests (f) are critical for priority determination.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.