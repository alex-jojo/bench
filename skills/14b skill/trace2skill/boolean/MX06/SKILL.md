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
The deadline fact d is binary: d=1 if any explicit deadline is stated (regardless of proximity), d=0 otherwise. Do not compare timeframes (e.g., 6 hours vs. 72 hours). Always verify d by checking if the email explicitly states a deadline, regardless of its proximity.

### Fact Verification Checklist
Before applying conditions, explicitly confirm:
- a: Service failure reported?
- b: Customer business affected?
- c: No workaround available? (Note: c=true means workaround is unavailable)
- d: Explicit deadline mentioned?
- e: Sender is executive?
- f: Urgent/immediate action explicitly requested?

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

### Decision Flow
1. Evaluate the three ordered conditions in sequence. The first matching condition determines the priority.
2. If no conditions match, apply the default priority.
3. Conditions use specific facts: e.g., (a AND b) for P0, (c AND d) for P1, and (e OR f) for P2.

### Priority Condition Evaluation Order
1. **First Condition**: Check if `a AND b` (service failure + business impact) → assign P0.
2. **Second Condition**: Check if `c AND d` (no workaround + explicit deadline) → assign P1.
3. **Third Condition**: Check if `e OR f` (executive sender OR explicit urgent request) → assign P2.
Default: Assign P3 if none apply.

### Example from Success Record H01
When `a=true` (service failure) and `b=true` (business impact), the first condition triggers P0 immediately. If `a=true` but `b=false`, the first condition fails, and the evaluation proceeds to the second condition.

### Example from Success Record H03
- Facts: f=T (urgent), c=T (no workaround), a=F, b=F, d=F, e=F
- Conditions: (a AND b) → false; (c AND d) → false; (e OR f) → true (but f alone maps to P2 unless higher conditions apply).
- Result: P2.

### Key Rules
- Always prioritize explicit urgency (f) over deadlines (d)
- Absence of deadline (d=false) excludes P1 conditions
- Service failure (a) requires business impact (b) to trigger P0
- (e AND c) scenarios are incorporated into P2 when a AND b are false

### Validation Checkpoints
Before submission, verify:
1. Does the email explicitly state `a=true` and `b=true`? If yes, prioritize P0.
2. Is `c=true` (no workaround) AND `d=true` (deadline) present? If not, rule out P1.
3. Does the request explicitly ask for urgency (`f=true`) or is the sender an executive (`e=true`)? If not, confirm P3.

## Output format

Return the selected priority in the response format specified by the current task. Urgency signals from executives (e=true) with explicit requests (f=true) take precedence over all other factors in determining P0 classification.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
