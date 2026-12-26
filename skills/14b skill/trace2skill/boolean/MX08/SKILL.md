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

### Fact Verification Protocol
1. Explicitly confirm each of the six facts (a-f) by direct reference to the email text.
2. For service failure (a), only mark true if the email explicitly states a technical issue.
3. For workaround existence (c), only mark false if the email explicitly states no alternatives.

### Condition Evaluation Order
1. Always evaluate conditions in the exact sequence defined by the instance: (a AND b AND c) → (d AND e) → (f). Apply the first matching condition immediately, skipping lower-priority conditions.
2. Deadlines (d) only trigger P1 if they are the first-matching condition; otherwise, they are secondary/tertiary factors.
3. Urgent request (f) only applies when no deadline (d) is present and no higher conditions match.

### Priority Decision Conditions
Evaluate these conditions in order, using the first true condition:
1. **P0**: (a AND b AND c) - Service failure, business impact, no workaround
2. **P1**: (d AND e) - Explicit deadline with executive sender
3. **P2**: (f) - Urgent request
Default: **P3** if none apply

### Critical Priority Rules
- **Executive sender (e=true)** requires additional factors (d=true or a=true) to trigger higher priority. e=true alone defaults to P3.
- **P3** applies in cases like: f=true AND a=false (urgent request without service failure), d=true AND b=false (deadline with no business impact), or c=true AND d=false (workaround exists and no deadline).

### Evaluation Workflow
1. **Verify all six facts** (a-f) explicitly from the email content, noting explicit negations.
2. **Check conditions in strict order**: Apply the first matching condition from the three ordered rules. Do not combine facts ad hoc.
3. **Service status first**: If a=false (service normal), immediately skip any condition requiring a=true.
4. **Deadline interpretation**: Any explicit deadline (d=true) counts regardless of timeframe (6h, 24h, etc.).

### Six-Fact Verification Checklist
Before applying conditions, confirm the truth values of all six Boolean variables (a-f):
   - [ ] Service failure (a)
   - [ ] Business impact (b)
   - [ ] No workaround (c)
   - [ ] Deadline stated (d)
   - [ ] Executive sender (e)
   - [ ] Urgent request (f)

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
