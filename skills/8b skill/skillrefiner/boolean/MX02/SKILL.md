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
- **Condition 1**: (a AND b) OR c → P0 (Service failure impacting business or no workaround)
- **Condition 2**: d → P1 (Deadline present)
- **Condition 3**: e OR f → P2 (Executive sender or urgent request)
- **Default**: P3 (No critical factors)

## Key Observations
- **MX02/H17**: (b AND d) meets Condition 1 (service failure impacts business and deadline), but correct label P3 suggests Condition 1 does not override all cases.
- **MX02/H02**: (d AND e AND f) meets Condition 2 and 3, but correct label P1 indicates deadline takes precedence over executive sender/urgent request.
- **MX02/H13**: a is true, but (a AND b) is false (b is false), yet label P0 suggests a alone triggers P0.
- **MX02/H16**: c is true, but no other conditions apply, leading to default P3.

## Confidence
0.8
