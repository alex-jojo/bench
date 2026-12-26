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

### Condition Evaluation Order
1. Check if (e AND f) is true (executive urgent request) → P0
2. Else, check if (a AND b) OR d is true (service failure + business impact or deadline) → P0
3. Else, check if c is true (no workaround) → P1
Default: Assign P3 if none of the above apply.

### Fact Mapping
- a = service fault
- b = customer business affected
- c = no available alternative
- d = explicit deadline
- e = executive sender
- f = urgent request (false if schedule requested)

### Urgent Request Handling
If email asks to follow usual schedule, set f = false. This negates urgency even with deadlines or business impact.

### Priority Conditions
1. **P0**: (e AND f) OR (a AND b) OR d
2. **P1**: c OR (d AND NOT f)
3. **P2**: (e AND NOT a) OR (b AND NOT c)
4. **P3**: NOT a AND NOT b AND NOT c AND NOT d AND NOT e AND NOT f

### Key Checks
- Always verify (e AND f) first for P0
- Deadlines (d) and service failures (a) have higher priority than workarounds (c)
- Explicit schedule requests negate f, even with deadlines or business impact

### Fact Verification
1. Confirm all six facts (a-f) are explicitly stated
2. Validate deadline timing (d) as present/absent
3. Check for executive sender (e) role
4. Verify urgent request (f) presence, negating it if schedule requested

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
