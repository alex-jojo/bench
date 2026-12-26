---
name: email-priority-evaluation-framework
description: |
  Abstract framework for determining email priority (P0-P3) through hierarchical evaluation of conditions involving service failures, business impact, deadlines, sender role, and urgency requests.
---

# Email Priority Evaluation Framework

## Purpose
Provide a high-level structure for evaluating email urgency by sequentially assessing three conditions (a, b, c) with sub-rules for deadlines (d), executive senders (e), and explicit urgency (f). Assigns priority based on the first matching rule, defaulting to P3 if no conditions apply.

## When to Use
When determining the urgency of an email based on combinations of service failure, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Inputs / Expected Context
- Email content with indicators for service failure (a), business impact (b), workaround availability (c), deadline (d), sender role (e), and urgency request (f).

## Workflow
1. **Condition 1 (P0):** If service failure (a), business impact (b), and no workaround (c) are all true, assign **P0** immediately. This overrides all other factors.
2. **Condition 2 (P1/P2):** If any of the following are true:
   - Deadline (d) is stated **and** sender is executive (e) → assign **P1**.
   - Deadline (d) is stated **or** explicit urgency (f) is requested **without** higher-priority conditions → assign **P1** or **P2** based on presence of business impact (b) or workaround status (c).
   - Executive sender (e) with explicit urgency (f) but no deadline (d) → assign **P2**.
3. **Condition 3 (P2):** If business impact (b) is true **and** no workaround (c) is available, assign **P2** regardless of other factors.
4. **Default (P3):** If none of the above conditions apply, assign **P3**.

## Verification
Confirm conditions are evaluated in sequence (a→b→c→d→e→f), and the first matching rule is applied. Ensure P3 is only used when all conditions fail.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- P0 takes precedence over all other conditions.
- P3 is the fallback only when no higher conditions are met.
- Executive sender (e) and urgency (f) influence P1/P2 but do not override P0.

## Output
A prioritized label (P0-P3) based on sequential evaluation of conditions and the first matching rule.
