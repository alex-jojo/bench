# Email Priority Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating conditions in a strict hierarchical order based on service status, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in sequence: (a AND c AND d) → (e AND f) → (b). Assign the first true condition's priority, defaulting to P3 if none apply.

## Retrieved Lessons
- **mx-email-priority-framework**: Conditions must be evaluated in strict order (P0 > P1 > P2 > P3). A deadline (d) alone does not trigger P1 unless paired with an executive sender (e). Urgency requests (f) only elevate priority to P2 when paired with an executive sender (e).
- **MX-mx12-h06**: P0 is triggered when service failure (a), business impact (b), and no workaround (c) are all true. Even if other conditions suggest urgency, P0 takes precedence.
- **MX-mx12-h05**: If an email requests to follow the usual schedule (¬f), even with a deadline (d) or executive sender (e), default to P3 unless a critical failure (a ∧ b ∧ ¬c) is present.

## Execution Checklist
1. Parse email content to identify facts a-f:
   - a: Service failure reported
   - b: Customer's business affected
   - c: No workaround available
   - d: Deadline stated
   - e: Sender is an executive
   - f: Urgent/immediate action requested

2. Evaluate conditions in order:
   - **Condition 1 (P0)**: If (a AND c AND d) are all true, assign **P0**.
   - **Condition 2 (P1)**: If (e AND f) are both true, assign **P1**.
   - **Condition 3 (P2)**: If (b) is true, assign **P2**.
   - **Default (P3)**: If none of the above conditions are met, assign **P3**.

3. Apply constraints:
   - Conditions must be evaluated in strict sequence; earlier conditions take precedence.
   - A deadline (d) alone does not trigger P1 unless paired with an executive sender (e).
   - Urgency requests (f) only elevate priority to P2 when paired with an executive sender (e).

## Cautions
- Ensure all six facts (a-f) are uniquely assigned across conditions. Verify condition order impacts priority assignment.
- Avoid assuming fact relationships not explicitly stated in the email.
- If the sender requests to follow the usual schedule (¬f), even with a deadline or executive status, default to P3 unless a critical failure (a ∧ b ∧ ¬c) is present.
- If a deadline (d) is stated but not paired with business impact (b), it does not override lower-priority conditions.

Current observations and environment feedback always override this skill.