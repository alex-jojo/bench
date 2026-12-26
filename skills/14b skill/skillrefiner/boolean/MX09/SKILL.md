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

## Learning objective

Infer the organization-specific mapping from email facts to P0, P1, P2, and P3 using the supplied labeled training records.
Identify which facts, combinations of facts, and decision order are supported by the recorded classifications. Express reusable decision conditions for classifying a new email under the same instance's convention.
Use email facts and supplied training labels or explicit correctness feedback as classification evidence. Distinguish a supplied label from a merely recorded submission.
The terminal Observation explicitly certifies classification correctness in the recorded feedback. A false value excludes the submitted priority without revealing the corrected priority.
Distinguish an observed fact-label combination from an inferred rule. State the evidence scope and unresolved uncertainty; do not invent unobserved decision boundaries or complete rules for unsupported categories.
During induction, use only the supplied training evidence from this instance. When applying the skill, classify the new email from its own facts using the learned conditions. Do not mix conventions across instances or import a generic urgency policy.
Preserve the stated provenance of the records; do not describe synthetic demonstrations as actual model rollouts.
Write the skill in English.

## Classification guidance

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

## Priority Conditions

### Condition 1: (a AND b AND NOT c) OR (e AND NOT f) → P0
- Supported by: MX09/H01 (e=1, f=0 → P0), MX09/H05 (a=1, b=0, c=1, d=1 → P0), MX09/H11 (a=1, b=1, c=1, d=1, e=1, f=0 → P3, but this contradicts and is unresolved)
- Conflicts: MX09/H11 indicates that even with a=1, b=1, c=1, d=1, e=1, f=0, P3 is correct, suggesting Condition 1 may not fully capture this case.

### Condition 2: (b AND NOT c) OR d → P1
- Supported by: MX09/H02 (b=1, c=1, d=1 → P1), MX09/H15 (d=1, e=1 → P1), MX09/H10 (c=1, d=1 → P1)
- Conflicts: MX09/H06 (c=1, d=1 → P0, but this contradicts and is unresolved)

### Condition 3: f → P2
- Supported by: MX09/H03 (e=1, f=1 → P2), MX09/H07 (f=1 → P2), MX09/H13 (f=1 → P2), MX09/H17 (e=1, f=1 → P2)

### Default: P3
- Applies when none of the above conditions are met.

## Key Observations
1. **MX09/H06**: c=1, d=1, submitted P3 was incorrect → implies Condition 1 or 2 should map to P0 or P1, but this contradicts current structure.
2. **MX09/H11**: a=1, b=1, c=1, d=1, e=1, f=0 → submitted P3 was correct, but Condition 1 would suggest P0. This indicates Condition 1 may have additional constraints.
3. **MX09/H03**: e=1, f=1 → P2, supporting Condition 3 taking precedence over Condition 1.
4. **MX09/H01**: e=1, f=0 → P0, supporting Condition 1.
5. **MX09/H05**: a=1, b=0, c=1, d=1 → P0, supporting Condition 1.
6. **MX09/H02**: b=1, c=1, d=1 → P1, supporting Condition 2.
7. **MX09/H15**: d=1, e=1 → P1, supporting Condition 2.
8. **MX09/H10**: c=1, d=1 → P1, supporting Condition 2.

## Unresolved Uncertainty
- The role of f in overriding other conditions (e.g., MX09/H11) requires clarification.
- The exact conditions under which a=1, b=1, c=1, d=1, e=1, f=0 map to P3 remain unresolved.
