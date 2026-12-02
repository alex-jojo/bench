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

When evaluating urgency, (a AND b AND c) explicitly triggers P0 regardless of other facts. Service status (a) only influences priority if explicitly tied to urgency conditions in the policy. For deadline (d) evaluation, any explicit deadline (regardless of time frame) counts as present. Combine with urgency flags (f) and executive status (e) for accurate P2 classification when no service failure (a) or business impact (b) is present.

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

### Critical Evaluation Steps
1. **Verify all six email facts (a-f)** explicitly before applying conditions. Check for service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgent request (f).
2. **Follow condition order strictly**: Apply the three ordered conditions sequentially. Only use the default if all conditions fail.
3. **Handle workaround availability (c) explicitly**: A true c (no workaround) increases urgency; false c (workaround exists) reduces it, even with a and b.
4. **Respect sender requests (f)**: An explicit request for urgency (f=true) overrides other factors; a request to follow the usual schedule (f=false) reduces urgency despite deadlines or service failures.

### Fact Validation Checklist
Before applying conditions, explicitly confirm:
- a: Service failure reported?
- b: Customer business impacted?
- c: No workaround available?
- d: Explicit deadline stated?
- e: Executive sender?
- f: Urgent/immediate action requested (not 'usual schedule')?

Misinterpreting any fact invalidates the classification.

### Priority Conditions Evaluation
Evaluate conditions in this order:
1. **P0**: If (a AND b AND c) is true (service failure + business impact + no workaround)
2. **P1**: If (d OR f) is true (deadline or explicit urgency request)
3. **P2**: If (e) is true (executive sender)
4. **P3**: Default if none of the above conditions match

Always validate all fact combinations against these conditions sequentially. Do not assume missing facts (e.g., a=false) affect urgency unless explicitly stated in policy.

### Key Classification Rules
- **Urgency First**: If f=true (explicit urgent request), classify as P0 immediately, overriding all other factors.
- **Deadline Requirements**: A stated deadline (d=true) only increases priority if paired with f=true. Deadlines alone (d=true, f=false) default to lower priority.
- **Executive Sender (e=true)**: When e=true, evaluate f and b. P0 requires f=true or confirmed business impact (b=true) with no workaround (c=false). e=true + d=true without f=true does not automatically trigger P0.
- **Workaround Impact**: If c=true (workaround exists), mitigate business disruption (b) and avoid P0/P1 escalation unless f=true. d=true + c=false typically maps to P2.
- **Default Behavior**: If none of the three ordered conditions apply, default to P3, even with multiple facts present. A 'follow usual schedule' request explicitly sets f=false, overriding urgency factors.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
