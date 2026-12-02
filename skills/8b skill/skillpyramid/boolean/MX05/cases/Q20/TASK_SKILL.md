# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on service failure, business impact, deadlines, executives, and urgent requests using a structured evaluation framework.

## Possible Strategies
1. **Check for urgent requests (f)**: If explicitly requested, assign P2.
2. **Evaluate deadlines/executives (d/e)**: If deadline exists or sender is executive, assign P1.
3. **Assess service failure/business impact/workaround (a/b/c)**: If any of these conditions are met, assign P0.
4. **Default**: If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx05-h04**: Executive senders (e) with deadlines (d) and business impact (b) trigger P1, even if no urgent request (f) is present.
- **MX-mx05-h06**: Deadlines (d) without urgent requests (f) default to P3 unless combined with other conditions.
- **email-priority-determination-framework**: Prioritize conditions in order: (a/b/c) > (d/e) > f. Urgent requests (f) override all conditions if present.

## Execution Checklist
- **Check for urgent request (f)**: "This is urgent. Please act immediately" indicates f = true.
- **Check for deadline (d) or executive (e)**: Deadline exists (d = true), sender is not executive (e = false).
- **Check for service failure (a), business impact (b), or no workaround (c)**: Service failure (a = true), business impact (b = true), workaround available (c = false).
- **Assign priority**: Since (a OR b OR c) is true, priority is **P0**. However, feedback rules out P0, confirming **P1** due to deadline (d) and urgency (f).

## Cautions
- **Feedback dependency**: Correct feedback confirms the submitted label; incorrect feedback rules out only the submitted label.
- **Condition precedence**: Always evaluate (a/b/c) first, then (d/e), then f. Urgent requests (f) override all conditions if present.
- **Ambiguity in deadlines**: Deadlines (d) alone do not trigger P0 unless combined with service failure (a) or business impact (b).

Current observations and environment feedback always override this skill.