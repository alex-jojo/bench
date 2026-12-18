---
name: email-priority
description: Classify one email into a priority category using learned organization conventions.
---
# Email priority classification

## Task interface
The initial Observation contains the complete email. Each task contains one email.
Submit exactly one of P0, P1, P2, or P3. Submission ends the task.
Each email permits one model output; no exploration or additional tool call is available.

## Public task semantics
The current task concerns one complete email.
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines 6, 24, 47, or 72 hours away all count as present; do not compare the number of hours.

## Classification guidance

## Output format
Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.

## Rules
- **Condition 1**: (a AND b) → P0 (Service failure + business impact)
- **Condition 2**: (c AND d) → P1 (No workaround + deadline)
- **Condition 3**: (e AND f) → P2 (Executive + urgent request)
- **Default**: P3 (No urgent factors)

## Key Observations
- MX05/H01 (e=true) → P2 (Executive alone triggers P2)
- MX05/H03 (e=true, f=false) → P1 (Executive without urgent request triggers P1)
- MX05/H11 (a=true, b=true) → P0 (Service failure + business impact triggers P0)
- MX05/H18 (c=true, d=true) → P0 (No workaround + deadline triggers P0)
- MX05/H20 (a=true, b=true, e=true, f=true) → P0 (Service failure + business impact overrides executive/urgent request)

