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

### Unified Priority Evaluation
1. **Executive First (e=True)**: Always check first. If true, assign P0 regardless of other factors.
2. **Urgency > Deadline**: If no executive, check f=True (urgent request) first. If true, assign P0. If false, check d=True (deadline). Deadlines justify P1 unless overridden by urgency.
3. **Service Impact (a=True) or Workaround Absence (c=True)**: Final check for P1/P2. Business impact (b=True) overrides technical status (a=True) if no executive/urgency.

### Priority Rules
- **P0**: (e=True) OR (f=True AND NOT d=True) OR (d=True AND e=True)
- **P1**: (d=True AND NOT e=True) OR (b=True AND NOT a=True) OR (f=True AND d=True)
- **P2**: (a=True OR c=True) AND NOT (d=True OR f=True OR e=True)
- **P3**: Default if no conditions apply

### Fact Interpretation
- **Deadline (d)**: Present if explicitly stated; 'usual schedule' phrases negate d=True.
- **Urgency (f)**: Only true for explicit requests ('urgent', 'immediate action'); 'follow schedule' makes f=False.
- **Executive (e)**: Verify sender role explicitly; overrides all other conditions.
- **Service Fault (a)**: True only if email explicitly states a service failure.
- **Business Impact (b)**: True if customer operations are blocked or delayed.
- **No Workaround (c)**: True only if email explicitly states no alternative solutions.

### Edge Case Handling
- Overlapping signals: Urgency (f=True) overrides deadlines (d=True) unless explicitly overridden by policy.
- Default Rule: If all conditions fail, **always select P3**. Do not infer priorities from context.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

- [priority-order](references/priority-order.md)


## File references/priority-order.md

## Priority Condition Order

### Rule 1: Executive Senders First
- If e=True, assign P0 immediately. This overrides all other conditions (d, f, a, c).
- Example: An email from a VP about a service outage (a=True) with no deadline (d=False) still gets P0 due to e=True.

### Rule 2: Urgency > Deadline
- If no executive sender, check f=True first. Explicit urgency (f=True) supersedes deadlines (d=True), even if distant.
- Example: An email with d=True (deadline in 72h) and f=True gets P0, while d=False and f=True gets P1.

### Rule 3: Service Impact
- If no executive sender or urgency, check a=True first. Service failure (a=True) takes precedence over c=True (no workaround).

