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

### Priority Decision Hierarchy
1. **Explicit Urgency (f=True)**: If the email explicitly requests urgent/immediate action (e.g., 'urgent', 'immediate', 'follow up'), assign **P0** regardless of other factors.
2. **Executive Sender (e=True)**: If the sender is an executive and no explicit urgency is stated, assign **P0** only if combined with a deadline (d=True) or business impact (b=True).
3. **Deadline/Workaround Conflict (d=True AND c=True)**: If a deadline is present with no workaround available, assign **P2**.
4. **Service Failure with Business Impact (a=True AND b=True)**: If a service failure affects the customer’s business, assign **P1**.
5. **Deadline or Business Impact (d=True OR b=True)**: If a deadline is present or business impact exists but no urgency/workaround conflict, assign **P1**.
6. **Default (P3)**: If none of the above apply, assign **P3** after verifying all six facts (a-f).

### Condition Evaluation Order
- **First**: Check for explicit urgency (f=True) — overrides all other conditions.
- **Second**: Verify executive sender (e=True) with urgency or deadline/business impact.
- **Third**: Evaluate deadline/workaround conflict (d=True AND c=True) or service failure (a=True) with business impact (b=True).
- **Fourth**: Confirm deadline (d=True) or business impact (b=True) alone.
- **Fifth**: Default to P3 if no conditions match.

### Fact Coverage
- **P0 Conditions**: (f=True) OR (e=True AND (d=True OR b=True))
- **P1 Conditions**: (d=True AND c=True) OR (a=True AND b=True) OR (d=True OR b=True)
- **P2 Conditions**: (d=True AND c=True)
- **P3 Default**: All other cases

Always validate all six Boolean facts (a-f) in this sequence before finalizing classification.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
