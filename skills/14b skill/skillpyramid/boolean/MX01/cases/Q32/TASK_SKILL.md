# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
1. **P0 Check**: Confirm if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. **P1 Check**: If not, check if either (business impact and no workaround) or a deadline (d) is present. If true, assign **P1**.
3. **P2 Check**: If not, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **P3 Default**: If none of the above conditions apply, default to **P3**.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Defines P0 as service failure + business impact + no workaround.
- **priority-evaluation-framework**: Structures P1 as business impact + deadline/no workaround.
- **MX-mx01-h20**: Notes urgent requests (f) override default priority if no higher conditions are met.
- **MX-mx01-h12**: Clarifies that deadlines (d) and executive sender (e) can trigger P1 but may require urgent request (f) for P2 if conditions are structured to prioritize it.

## Execution Checklist
1. **Check P0 Conditions**:
   - Confirm if service failure (a), business impact (b), and no workaround (c) are all true.
   - If true, assign **P0**.
2. **Check P1 Conditions**:
   - If P0 is false, check if either:
     - (business impact (b) AND no workaround (c)) is true, or
     - a deadline (d) is stated.
   - If true, assign **P1**.
3. **Check P2 Conditions**:
   - If P1 is false, check if the sender is an executive (e) or explicitly requests urgent action (f).
   - If true, assign **P2**.
4. **Default to P3**:
   - If none of the above conditions are met, assign **P3**.

## Cautions
- **Strict Order Evaluation**: Conditions must be evaluated in the order P0 > P1 > P2 > P3. Higher-priority conditions must be checked first.
- **Workaround Availability**: A workaround (¬c) can mitigate urgency but does not override deadlines (d) or executive requests (e).
- **Urgent Requests (f)**: If an urgent request (f) is true but higher conditions are not met, it may override the default (P3) to P2, depending on policy structure.
- **Deadline Parsing**: Ensure deadlines (d) are correctly identified, even if stated in natural language (e.g., "delivery must be completed by 09:00 on November 10").
- **Executive Role (e)**: The sender's executive role alone does not override P1 conditions unless combined with urgency (f) or other factors.

Current observations and environment feedback always override this skill.