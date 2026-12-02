# Complete skill directory

## File SKILL.md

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

### Priority Conditions
1. **P0**: (f AND d) — Urgent request with explicit deadline
2. **P0**: e — Executive sender
3. **P1**: (b AND c) — Customer business affected and no workaround available
4. **P2**: (a AND c) — Service fault with no workaround
5. **P3**: Default if none of the above apply

Always evaluate (f AND d) first, then e, followed by (b AND c). Verify all six facts (a-f) systematically and apply conditions in strict order.

## Output format

Return the selected priority in the response format specified by the current task.
### Critical Evaluation Steps
- Verify (f AND d) first; this combination overrides all other factors.
- Confirm executive sender (e) status before checking other conditions.
- Ensure all six facts (a-f) are explicitly evaluated in order, with no fact reused across conditions.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

- [classification-evidence](references/classification-evidence.md)

- [classification-patterns](references/classification-patterns.md)


## File references/classification-evidence.md

## Deadline vs. Urgency Distinction
Deadlines (d) indicate target completion times but do not inherently imply urgency. Explicit urgency requests (f) require immediate action regardless of deadlines. Always prioritize f over d in conflicting scenarios.

## File references/classification-patterns.md

## Priority Pattern Examples
### P0 Triggers
- e=true (executive sender)
- (f=true AND d=true) (urgent request with deadline)
- (b=true AND c=true) (customer impact with no workaround)

### P1 Triggers
- (a=true AND c=true) (service fault with no workaround)

### P2/P3
- No deadline, no executive, and (b=false OR c=true) indicates lower urgency

*Always apply executive status first, then deadlines, then business impact analysis.*

