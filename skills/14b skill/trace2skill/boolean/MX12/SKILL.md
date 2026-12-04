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
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present (any stated deadline, regardless of timeframe) and d=0 when absent. Do not compare numeric deadlines; presence alone triggers d=true.

### Priority Order Reminder
Priorities are ordered P0 (highest urgency) to P3 (lowest). Always verify that conditions map to the correct priority level in this sequence.

### Critical Override Rule
The presence of f=false (usual schedule request) takes precedence over all other factors, including deadlines (d) and no workaround (c). This explicitly overrides potential P0 conditions.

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


## Classification guidance

## Classification guidance

### Priority Evaluation Order
Evaluate the following conditions in sequence, applying the first true condition:
1. **(e AND f)** → P0 (Executive sender + explicit urgent request)
2. **(b AND c)** → P1 (Business impact + no workaround)
3. **(a AND d)** → P2 (Service failure with deadline)
Default to P3 if none apply.

### Urgency Override Rule
When f=TRUE (explicit urgent request), it supersedes all other factors including sender role (e), deadline proximity, or business impact (b). This must be evaluated before any other condition.

### Fact Validation Checklist
- Confirm service failure (a)
- Verify business impact (b)
- Check workaround availability (c)
- Identify deadline presence (d)
- Note executive sender status (e)
- Validate urgency request (f)

### Verification Checklist
1. Explicitly map all six email facts (a-f) to their Boolean values
2. Evaluate conditions in strict sequence (1→2→3)
3. Confirm no condition is evaluated after a higher-priority one is triggered
4. Only apply default P3 when all conditions are explicitly false