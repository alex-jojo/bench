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

### Deadline Evaluation Clarification
A stated deadline (d=1) must be accompanied by an explicit urgency request (f=1) to qualify for higher priority classifications. A deadline with f=0 (e.g., 'follow usual schedule') should not trigger P0/P1.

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

### Structured Evaluation Process
1. **Verify all six facts (a-f) explicitly** from the email text before applying conditions. Explicit statements like 'customer work is unaffected' directly negate fact b.
2. **Evaluate conditions in strict sequence**: Check condition 1 (fact combinations) → condition 2 → condition 3. Only use the default if all conditions fail.
3. **Prioritize combined urgency triggers** first: Check if (f AND d) is true, which directly maps to P0.
4. **Balance urgency signals (f, d, e) with impact factors (b, c)** - presence of b=false or c=true may reduce priority even with urgency indicators.
5. **Validate all six Boolean variables (a-f)** explicitly against the email content before applying conditions.
6. **Treat fact e (executive sender) neutrally**—it only influences priority if explicitly required by a condition's logic (e.g., e AND a).
7. **Avoid single-factor assumptions**: Only assign priority based on the first matching condition, not isolated factors like deadlines or urgency requests alone.
8. **Use the first matching condition**; if none match, apply the default priority.

### Critical Validation Checks
- Cross-check fact b (customer business affected) against explicit email statements about operational status.
- Confirm fact d (deadline) by looking for any explicit completion deadline, regardless of proximity.
- Validate fact f (urgent request) by checking for explicit urgency language; a request to 'follow usual schedule' explicitly negates f.
- **Validation Checklist**: Explicitly verify all six variables (a-f) in the email text. Do not assume any variable state; confirm presence of deadlines, urgency requests, service failures, etc., through direct text analysis. Follow the ordered conditions strictly; do not skip earlier conditions to check later ones.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

- [classification-evidence](references/classification-evidence.md)

- [condition-mapping](references/condition-mapping.md)


## File references/classification-evidence.md

```markdown
# Combined Condition Examples

## P0 Triggers
- (f AND d): Urgent request + explicit deadline (e.g., "This is urgent. Please act immediately" with a stated deadline)

## P1 Triggers
- (a AND b AND c): Service failure affecting business with no workaround

## P2 Triggers
- (d AND NOT f): Deadline present but no explicit urgency request

## P3 Default
- None of the above conditions match
```

## File references/condition-mapping.md

```markdown
# Condition Fact Mapping

## Priority Conditions

### P0 Condition
(a AND b) OR (d AND f AND e)
- Requires service failure (a) and business impact (b), OR
- Deadline (d) + urgent request (f) + executive sender (e)

### P1 Condition
(c AND b) OR (d AND f)
- No workaround (c) and business impact (b), OR
- Deadline (d) + urgent request (f)

### P2 Condition
(b AND d) OR (e AND f)
- Business impact (b) with deadline (d), OR
- Executive sender (e) with urgent request (f)

### Default (P3)
No conditions met
```

