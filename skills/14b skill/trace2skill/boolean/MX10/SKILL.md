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

### Deadline and Urgency Clarifications
- **Deadline (d)**: Set to 1 if any explicit deadline exists (e.g., 'must be done by Friday'), regardless of temporal proximity.
- **Urgency Flag (f)**: Set to 1 if the email contains an explicit urgent request (e.g., 'urgent', 'immediate action'). A request to follow the usual schedule definitively sets f=0, overriding other urgency indicators.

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

### Priority Decision Conditions
Evaluate conditions in this strict order:
1. **P0**: (e AND f) OR (d AND f) — Executive urgency or deadline with urgency demand
2. **P1**: (a AND b AND c) — Service failure affecting business with no workaround
3. **P2**: (b AND d) — Business impact with stated deadline
4. **Default P3**: All other cases

**Critical Rules**:
- Urgency factors (f, d, e) override workaround availability (c)
- Conditions must be evaluated sequentially; stop at the first match
- Explicit urgency requests (f=1) take precedence over all other factors

### Step-by-Step Evaluation Workflow
1. **Parse Facts**: Identify all six Boolean facts (a-f) from the email
2. **Check P0**: If (e AND f) OR (d AND f) is true, classify as P0
3. **Check P1**: If (a AND b AND c) is true, classify as P1
4. **Check P2**: If (b AND d) is true, classify as P2
5. **Default P3**: If none apply, classify as P3

**Key Interactions**:
- Executive sender (e=1) without urgency request (f=0) does not automatically trigger higher priority
- Workaround availability (c=1) reduces urgency even with business impact (b=1)
- Deadline (d=1) must be evaluated in all conditions, even if distant

### Critical Priority Patterns
- **P0 (Executive Urgency)**: (e=1 AND f=1) OR (d=1 AND f=1)
- **P1 (Service Failure)**: (a=1 AND b=1 AND c=1)
- **P2 (Business Deadline)**: (b=1 AND d=1)
- **P3 (Default)**: All other combinations

**Evaluation Order Reminder**: Always check conditions in sequence: P0 → P1 → P2 → P3. Never assume hierarchy between facts unless explicitly stated in conditions.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
