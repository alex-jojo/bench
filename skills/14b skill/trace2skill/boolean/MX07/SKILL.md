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
Always evaluate combinations of facts (e.g., d AND b) rather than isolated variables when determining priority levels. An explicit urgency request (f=true) overrides deadline considerations (d).

## Learning objective

Infer the organization-specific mapping from email facts to P0, P1, P2, and P3 using the supplied labeled training records.
Identify which facts, combinations of facts, and decision order are supported by the recorded classifications. Express reusable decision conditions for classifying a new email under the same instance's convention.
Use email facts and supplied training labels or explicit correctness feedback as classification evidence. Distinguish a supplied label from a merely recorded submission.
The terminal Observation explicitly certifies classification correctness in the recorded feedback. A false value excludes the submitted priority without revealing the corrected priority.
Distinguish an observed fact-label combination from an inferred rule. State the evidence scope and unresolved uncertainty; do not invent unobserved decision boundaries or complete rules for unsupported categories.
During induction, use only the supplied training evidence from this instance. When applying the skill, classify the new email from its own facts using the learned conditions. Do not mix conventions across instances or import a generic urgency policy.
Preserve the stated provenance of the records; do not describe synthetic demonstrations as actual model rollouts.
Write the skill in English.

### Critical Evaluation Order
Always follow the three-condition sequence: (e AND f) → (a AND b AND c) → d. This order determines priority assignment and must not be altered.

## Classification guidance

### Priority Condition Hierarchy
Evaluate conditions in strict order:
1. **P0**: (e AND f) — Executive sender with explicit urgent request
2. **P1**: (a AND b AND c) — Service failure affecting business with no workaround
3. **P2**: d — Deadline explicitly stated
4. **P3**: Default — No urgent conditions met

Explicit urgency requests (f) override deadlines (d). When both e and f are present, no other factors are considered.

### Fact Validation Checklist
Before applying conditions, explicitly document:
- [ ] a: Service failure reported?
- [ ] b: Customer business affected?
- [ ] c: No workaround available?
- [ ] d: Deadline explicitly stated?
- [ ] e: Executive sender?
- [ ] f: Urgent/immediate action requested?

### Step-by-step classification workflow
1. Extract all six email facts (a-f) explicitly from the email content
2. Evaluate conditions in strict order: check if any of the three ordered conditions are met
3. For each condition, verify if its required facts are present
4. Use the first matching condition's priority; if none match, use the default priority
5. Validate all six facts against the conditions to ensure no critical combinations are missed
6. Remember priority hierarchy: P0 > P1 > P2 > P3

### Key Evaluation Principles
- **Check for explicit urgency (f) first**: If the email contains a direct request for urgent/immediate action (f=true), prioritize higher urgency (P0/P1) regardless of other factors.
- **Critical Impact First**: Always evaluate service failure (a), business impact (b), and workaround availability (c) before considering deadlines (d), urgency requests (f), or executive sender status (e).
- **Deadline Context**: A stated deadline (d) only matters if paired with a, b, or c being true. Isolated deadlines (d=1) with no impact factors default to lower priority.
- **Executive Sender**: e=true must be combined with a, b, or c to elevate priority. Standalone executive requests do not override default rules.
- **Workaround Availability**: c=true (no workaround) increases urgency; c=false (workaround exists) suppresses urgency even with d=1 or f=1.
- **Override Rules**: If f=false (request to follow usual schedule), override urgency despite deadlines, business impact, or executive sender status.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
