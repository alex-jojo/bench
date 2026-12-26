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

## Rules

### Ordered Conditions
1. **(a AND b AND c) OR d → P2**
   - Supported by H05, H09, H11 (service failure + business impact + no workaround, or explicit deadline triggers P2).
   - Contradicted by H07 (d, e, f true but P3 correct; resolved by noting that (a AND b AND c) is false in H07, so d triggers P2, but H07's correct label is P3, suggesting this condition may not be universally valid).

2. **e → P1**
   - Supported by H01 (executive sender with no other urgency conditions triggers P1).
   - Contradicted by H19 (e and c true, but P1 is correct; aligns with this rule).

3. **f → P0**
   - Supported by H03, H13, H17 (explicit urgent request triggers P0).
   - Contradicted by H07 (f true but P3 correct; resolved by noting that (a AND b AND c) is false, so f should trigger P0, but H07's label is P3, indicating an exception or missing condition).

### Default
- **P3** (applies when none of the conditions are met).

## Key Observations
- **H01**: e → P1 (correct). Confirms condition 2.
- **H03**: f → P0 (correct). Confirms condition 3.
- **H07**: e, f, d → P3 (correct). Contradicts condition 3 (f true should trigger P0), suggesting a missing exception.
- **H19**: e and c → P1 (correct). Aligns with condition 2.
- **H05**: (b AND c) OR d → P1 (correct). Suggests condition 1 may not be accurate, but (a AND b AND c) is false here.
- **H09**: a, b, c, f → P2 (correct). Aligns with condition 1 (a AND b AND c true triggers P2).
- **H17**: f → P0 (correct). Confirms condition 3.
- **H11**: a, b, c, d, e → P2 (correct). Aligns with condition 1 (a AND b AND c true triggers P2).

## Unresolved Uncertainty
- **H07** and **H05** suggest potential inconsistencies in condition 1 and 3. The presence of e and d in H07 may override condition 3, but this is not explicitly modeled. Further data would be needed to refine the conditions.
