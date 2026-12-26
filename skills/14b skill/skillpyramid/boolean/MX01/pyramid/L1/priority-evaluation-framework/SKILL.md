---
name: priority-evaluation-framework
description: |
  Evaluate email priority based on structured conditions: service failure + business impact + no workaround (P0), business impact + no workaround or deadline (P1), executive sender or urgent request (P2), default to P3 if none apply.
---

# Priority Evaluation Framework

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## When to Use
When assessing the urgency of an email for task prioritization, following the organization's defined priority rules.

## Inputs / Expected Context
- Observations about the email content (service failure, business impact, workaround availability, deadline, sender role, urgency request)
- Contextual understanding of the priority evaluation rules

## Workflow
1. Check if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. If not, check if either (business impact and no workaround) or a deadline (d) is present. If true, assign **P1**.
3. If not, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. If none of the above conditions apply, default to **P3**.

## Verification
- Confirm the first true condition in the sequence is applied.
- Ensure no higher-priority condition is overlooked.
- Validate that the default (P3) is used when all conditions fail.

## Constraints / Guardrails
- Conditions must be evaluated in strict order.
- A workaround (¬c) can mitigate urgency but not override deadlines or executive requests.
- Executive sender (e) alone does not override urgency requests (f) unless combined with other factors.

## Output
A priority label (P0, P1, P2, or P3) assigned based on the structured evaluation of the email's content and context.
