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

### Step-by-Step Evaluation Process
1. **Verify all six facts (a-f) explicitly**: Systematically check the email for:
   - a: Service failure reported
   - b: Customer business affected
   - c: No workaround available
   - d: Explicit deadline stated
   - e: Executive sender
   - f: Urgent/immediate action requested
2. **Evaluate conditions in strict order**: Apply the first true condition from the three ordered rules. If none match, use the default (P3).
3. **Map conditions to priorities**: The first true condition determines the priority (P0, P1, or P2). The default (P3) is only used when no conditions are met.
4. **Handle logical operators precisely**: For conditions like (a AND b) OR c, evaluate AND operations before OR. A true value in any part of the expression triggers the condition.

### Condition Evaluation Order
1. **First Condition**: (a AND d) → P0
2. **Second Condition**: (b AND c) → P1
3. **Third Condition**: (e OR f) → P2
4. **Default**: P3 (only if all conditions are false)

Always verify each condition in sequence using the six Boolean facts. For example, if (a AND d) is true, select P0 immediately without checking later conditions. If (b AND c) is true, select P1. If (e OR f) is true, select P2. If none are true, default to P3.

### Key Rules
- **Urgency Priority**: If f is true (urgent request) and d is true (deadline), this combination triggers P0 only if (a AND d) is not already true.
- **Avoid Sender Bias**: The sender's executive status (e) does not override explicit urgency (f) or other priority rules unless (e OR f) is the first matching condition.
- **Procedural Instructions**: A request to follow the usual schedule explicitly sets f=false but continues evaluating other conditions.

### Validation Checklist
- Confirm explicit deadline (d) is treated as binary (any timeframe counts)
- Verify f is false if request follows usual schedule
- Ensure P0 requires both service failure (a) and deadline (d)
- Never assign P0 without service failure (a) even if deadline is imminent
- Always apply the first matching condition in order; later conditions are ignored
- Executive sender (e) triggers P2 only if no higher-priority conditions match
- Business impact (b) and no workaround (c) together trigger P1, independent of other factors

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
