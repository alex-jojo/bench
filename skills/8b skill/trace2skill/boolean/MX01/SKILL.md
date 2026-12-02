# Complete skill directory

## File SKILL.md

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

### Priority Rules
1. **Check for explicit urgent request (f) first**: If true, classify as P0 regardless of other conditions.
2. **Verify all six facts (a-f)** systematically before applying rules.
3. **Follow condition order strictly**: The first true condition determines priority. Deadlines (d) only matter if f is false.
4. **Default to P3** if no conditions apply.

### Condition Order
1. (f) Explicit urgent request → P0
2. (d AND b) Deadline with business impact → P1
3. (e AND a AND c) Executive sender with service fault and no workaround → P2

### Critical Evaluation Steps
- **Verify urgency**: Check if deadline (d) or explicit urgency (f) exists before considering executive sender (e) for P0.
- **Systematic condition order**: Evaluate conditions sequentially - (f) > (d AND b) > (e AND a AND c) > default.
- **Workaround impact**: Explicitly note that available workarounds (c=false) reduce urgency, even if other factors suggest higher priority.
- **Executive caveat**: Executive sender (e) alone never justifies P0 without concurrent d or f.

### Deadline Handling
- **Always treat d as a standalone priority driver**: A deadline (e.g., 'must be completed by 09:00') justifies higher priority regardless of other factors.
- **Schedule instructions (e.g., 'follow usual schedule') only negate f, not d**: Deadlines remain critical even if urgency requests are explicitly dismissed.

### Critical Warning
Failure to follow the exact condition order or default rule is the most common error. Always validate all six facts against the policy's three conditions in sequence before selecting a priority.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

- [Service failure patterns](references/service-failure-patterns.md)


## File references/service-failure-patterns.md

## Service Failure Priority Rules
1. **P0 Trigger**: a=true AND b=true AND c=true (service fault, business impact, no workaround)
2. **P0 Override**: Any P0-triggering condition supersedes lower-priority conditions
3. **Evaluation Order**: Check P0 conditions first, then P1/P2 conditions, then default to P3

### Common Pitfalls
- Do not assume deadlines (d) or urgency (f) override service failure patterns
- Always verify all three service failure factors before considering other conditions

