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

### Verify All Facts First
- Confirm a=service fault, b=customer business affected, c=no available alternative, d=explicit deadline, e=executive sender, f=urgent request (even if deadline is near). A request to follow the usual schedule makes f=false.

### Condition Order and Logical Precedence
1. If (f AND (NOT d)) → P0
2. If (d AND f) → P0
3. If (e AND (NOT d AND NOT f)) → P1
4. Default: P3 (unless b is true → P1)

### Key Overrides
- Explicit urgent request (f=true) always overrides other factors when applicable.
- Deadlines (d=true) are only relevant if no workaround (c=false).

### Combined Urgency Check
If (d AND f) is true, prioritize as P0. This combination indicates both a deadline and explicit urgent request, requiring immediate attention.

### Fact Verification Step
Before applying conditions, explicitly verify all six facts (a, b, c, d, e, f) to ensure accurate evaluation. Misinterpretation of any fact can lead to incorrect priority assignment.

### Priority Conditions
1. **Urgent Request (f)**: If `f` is true, prioritize **P0**.
2. **Customer Impact & Executive (b AND e)**: If `b` and `e` are both true, prioritize **P1**.
3. **Service Fault/Deadline/No Workaround (a OR d OR c)**: If `a`, `d`, or `c` is true, prioritize **P2**.
4. **Default**: If none of the above, assign **P3**.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
