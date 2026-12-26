# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured hierarchy of conditions: service failure, business impact, workaround status, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check if **service failure (a)**, **business impact (b)**, and **workaround exists (¬c)** are all true → assign **P0**.
2. If not, check if **no workaround (c)** or **deadline (d)** is true → assign **P1**.
3. If not, check if **executive sender (e)** or **urgent request (f)** is true → assign **P2**.
4. Default to **P3** if none apply.

## Retrieved Lessons
- **priority-evaluation-ordered-conditions**: Confirms strict evaluation order (P0 → P1 → P2 → P3) with explicit condition-to-priority mapping.
- **email-priority-evaluation-framework**: Reinforces hierarchical evaluation and guardrails against overriding lower-level conditions.
- **Service-Failure-Business-Impact-No-Workaround-P0**: Highlights that P0 requires all three conditions (a, b, ¬c) to be explicitly true.
- **MX-mx05-h04**: Notes that even if e (executive sender) is true, P2 is assigned only if no higher-priority conditions are met.
- **MX-mx05-h15**: Clarifies that P3 is default when no higher conditions apply, even with deadlines or executive senders.
- **MX-mx05-h09**: Emphasizes that P1 requires (a AND f) even if b or c are false.

## Execution Checklist
1. **Check for P0**: Confirm:
   - a (service failure) is true.
   - b (business impact) is true.
   - c (no workaround) is false.
   - If all true → assign **P0**.

2. **Check for P1**: Confirm:
   - c (no workaround) is true **OR**
   - d (deadline) is true.
   - If either is true → assign **P1**.

3. **Check for P2**: Confirm:
   - e (executive sender) is true **OR**
   - f (urgent request) is true.
   - If either is true → assign **P2**.

4. **Default to P3**: If none of the above apply → assign **P3**.

5. **Guardrails**:
   - Strictly follow evaluation order (P0 → P1 → P2 → P3).
   - Do not assume urgency (e/f) overrides conditions unless no higher-priority conditions are met.
   - Explicitly verify that conditions are stated in the email (e.g., "deadline" for d, "urgent" for f).

## Cautions
- **Condition Overlap**: Ensure no lower-level skills (e.g., P0/P1) bypass the hierarchy when higher conditions are unmet.
- **Ambiguous Requests**: If the sender is an executive (e) but instructs to follow the usual schedule (f is false), P2 is still assigned if no higher conditions apply.
- **Default P3**: Only assign P3 when no higher conditions are explicitly met, even if deadlines or executive senders are present.
- **Workaround Clarification**: Verify if "workaround available" (¬c) is explicitly stated; assume c is false if not mentioned.

Current observations and environment feedback always override this skill.