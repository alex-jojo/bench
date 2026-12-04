# Email Priority Evaluation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email urgency (P0-P3) using a hierarchical evaluation of service failure, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate three hierarchical conditions in sequence:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If deadline (d) is stated and sender is executive (e) → assign P1
3. If business impact (b) and no workaround (c) are true → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From email-priority-evaluation-framework: Conditions must be evaluated in sequence (a → b → c → d → e → f), with P0 taking precedence over all other conditions.
- From MX-mx08-h20: When a, b, and c are all true, assign P0 immediately regardless of deadlines or sender role.
- From MX-mx08-h18: If b (business impact) and c (no workaround) are both true, assign P1 even if a (service failure) is false.

## Execution Checklist
1. **Check Condition 1 (P0):** Confirm if service failure (a), business impact (b), and no workaround (c) are all true. If yes, assign **P0**.
2. **Check Condition 2 (P1):** If deadline (d) is stated **and** sender is executive (e), assign **P1**.
3. **Check Condition 3 (P2):** If business impact (b) is true **and** no workaround (c) is available, assign **P2**.
4. **Default (P3):** If none of the above conditions apply, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- P0 takes precedence over all other conditions.
- P3 is only used when no higher conditions are met.
- Executive sender (e) and urgency (f) influence P1/P2 but do not override P0.
- Ambiguous cases may require additional context or clarification.

Current observations and environment feedback always override this skill.