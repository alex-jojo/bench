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

### Priority Decision Conditions
Apply these ordered conditions:

1. **P0**: If (f AND d) is true → Urgent request with deadline triggers highest urgency
2. **P1**: If (a AND b AND c) is true → Service failure, business impact, no workaround
3. **P2**: If (e) is true → Executive sender

Default: Assign **P3** if none of the above conditions match.

### Key Constraints
- Conditions are evaluated in sequence; first match determines priority
- (f AND d) alone triggers P0 even if other factors are false
- (a AND b AND c) triggers P1 only if (f AND d) is false
- (e) triggers P2 only if higher conditions fail
- Deadlines (d=true) alone do not trigger P0/P1 without urgent request (f=true)
- Workaround availability (c=true) or service normalcy (a=false) blocks P0 classification

### Special Cases
- When (a AND b) is true and no urgency factors (c, d, e, f) are present → Classify as P1 (H13)
- When (d AND e) is true and (a OR f) is false → Classify as P2 (H17)

### Fact Checklist
Systematically verify all six Boolean variables (a-f) against the three conditions using this template:
| Fact Combination | Condition | Priority |
|------------------|----------|---------|
| f AND d          | Condition 1 | P0 |
| a AND b AND c    | Condition 1 | P1 |
| e                | Condition 1 | P2 |

### Critical Notes
- **Urgency (f)** takes precedence regardless of sender role (e). Even non-executive requests with f=1 require immediate attention.
- **Combined urgency signals**: If (d=deadline AND e=executive AND f=urgent request) is true, assign P0 immediately.
- **Evaluate all logical components** of conditions (e.g., check (f AND d) in Condition 1 before proceeding).
- **Avoid b=false bias**: The absence of customer impact (b=false) does not negate other urgency indicators.
- **Condition evaluation order**: Check three-variable conditions first (e.g., a AND b AND c), then single-variable conditions (e). Default to P3 only if no conditions match.
- **Fact clarifications**:
  - Fact c (no workaround) is only true when email explicitly states no workaround exists. Presence of workaround makes c=false and does not lower priority.
  - Executive sender (e) must be explicitly recognized and prioritized in condition evaluation.

## Output format

Return the selected priority in the response format specified by the current task.

### Default Priority
If no conditions are met, the default priority is P3. This applies when all three conditions evaluate to false, as confirmed in instance H01.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

- [classification-evidence](references/classification-evidence.md)


## File references/classification-evidence.md

```markdown
# Condition Examples

## Condition 1: (f AND d)
- f=urgent request
- d=explicit deadline
→ P0

## Condition 2: (a AND b AND c)
- a=service failure
- b=customer business affected
- c=no workaround
→ P1

## Condition 3: e=executive sender
→ P2

## Default
If none apply → P3
```

