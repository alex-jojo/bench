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

### Deadline Interpretation
Deadlines (d) are only considered present if explicitly stated (e.g., "by 5 PM"). Numerical time comparisons are not performed.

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

### Critical Fact Verification
- Explicitly confirm each of the six facts (a-f) from the email text
- Evaluate conditions in order: (a AND b) → P0, then e → P1, then (d OR f) → P2. Default: P3
- If fact f (urgent request) is true, this overrides any deadline (d) or executive (e) status
- Fact c (no workaround) directly elevates priority to P0 when true

### Urgent Request Handling
- When deadlines (d) and executive senders (e) are present, explicitly check if the email requests adherence to usual schedules (f), which negates urgency
- For customer impact (b) and workaround availability (c): if b is true and c is false, this combination increases urgency. If b is false and c is true, this combination reduces urgency

### Logical Condition Evaluation
- Always check logical combinations like (c AND d) before other conditions
- Verify condition logic accurately. For example, (c AND d) is true only if both c and d are true
- Align priority mapping with condition truth. If a condition is true, directly apply the corresponding priority as defined by the organization's policy

### Verification Steps
1. **Cross-check all six facts (a, b, c, d, e, f)** directly from the email text. Misreading a single fact invalidates the entire priority calculation.
2. **Evaluate conditions in strict order**: Check the first condition first. If it's true, apply its priority. If not, proceed to the next condition.
3. **Avoid assuming facts**: Confirm each fact's truth value explicitly stated in the email (e.g., service status, deadlines, executive sender).

### Condition Evaluation Rules
- **First true condition determines priority**. If none apply, use the default branch.
- **Conditions use exact logical forms**: One variable, AND of two/three variables, OR of two/three variables, or (AND of two) OR third.
- **No negation or nested logic**: Use only the six facts as defined in the task structure.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
