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
1. **P0**: If `f` (explicit urgency) is true, assign P0 immediately. Urgent requests override all other factors, including deadlines (d) and workarounds (c).
2. **P2**: If `(d AND b)` (deadline + business impact) is true and `f` is false, assign P2.
3. **P1**: If `(c OR a AND b)` (no workaround or service failure + business impact) is true and none of the above apply, assign P1.
4. **P3**: Default to P3 if none of the above conditions are met.

### Systematic Evaluation
- Verify all six facts (a-f) explicitly using the [urgency checklist](references/urgency-checklist.md).
- Prioritize combinations over single factors (e.g., `f` > `d` alone).
- 'Follow usual schedule' only affects `f` (set to false) but does not negate `d` (deadline remains active).

### Executive Sender Handling
- If `e` (executive) is true and `f` is true, assign P0.
- If `e` is true but `f` is false, evaluate based on other conditions (e.g., `(d AND b)` for P2).
- Executives never override other conditions alone.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.


## File references/urgency-checklist.md

## Explicit Urgency Indicators
Phrases like 'urgent', 'immediate action required', 'please act now', or 'deadline approaching' directly satisfy condition f. Always verify these before considering other factors.

## Fact Extraction Template
- [ ] a: Service failure mentioned?
- [ ] b: Business impact stated?
- [ ] c: No workaround available?
- [ ] d: Explicit deadline present?
- [ ] e: Sender is executive?
- [ ] f: Urgent/immediate action requested?

Use this template to methodically extract facts before applying conditions.

