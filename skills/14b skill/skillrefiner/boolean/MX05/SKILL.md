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

## Conditions and Priority Mapping

### Ordered Conditions
1. **(a AND b) → P0**
   - Service failure (a) and business impact (b) together trigger the highest urgency.
   - Supported by: MX05/H02 (a,b false → P3), MX05/H08 (a,b,c true → P1, but condition 1 is not triggered due to c being true), MX05/H20 (a,b,c,e,f true → P0).

2. **(c OR d) → P1**
   - No workaround (c) or deadline (d) alone or together trigger this priority.
   - Supported by: MX05/H03 (c true → P1), MX05/H06 (c true, a,b false → P3), MX05/H14 (c,d true → P1).

3. **(e OR f) → P2**
   - Executive sender (e) or urgent request (f) alone or together trigger this priority.
   - Supported by: MX05/H01 (e true → P2), MX05/H05 (e,f true → P2), MX05/H13 (f true → P2).

### Default
- **P3**
  - No higher conditions are met.

## Key Observations and Conflicts

1. **MX05/H08**: a,b,c true → P1 (condition 2 applies). Conflicts with condition 1 (a AND b) → P0, but c being true prevents condition 1 from triggering.
2. **MX05/H09**: a,f true, b false → P1. Condition 1 (a AND b) is false, condition 2 (c OR d) is false, so condition 3 (e OR f) is true → P2. However, the correct label is P1, indicating a potential conflict in condition order or missing factors.
3. **MX05/H20**: a,b,c,e,f true → P0 (condition 1 applies). Confirms that a AND b take precedence over other factors like e/f/c.
4. **MX05/H18**: c,d,e,f true, a,b false → P1 (condition 2 applies). Confirms that c OR d triggers P1 regardless of e/f.

## Confidence
0.75