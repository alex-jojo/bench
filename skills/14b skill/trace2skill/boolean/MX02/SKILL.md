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

When evaluating conditions, always process them in the specified order. Each condition may include multiple facts joined by AND/OR; no single fact should be evaluated in isolation. Verify that all six email facts (a-f) are considered across the three conditions before reaching a conclusion.

If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines of any duration count as present. Note: Any explicit instruction to 'follow the usual schedule' makes f=false regardless of other factors.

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

### Critical Evaluation Order
1. **First check** if the email contains both an executive sender (e) and explicit deadline (d) - this combination triggers P0 priority.
2. **Second check** for other high-impact combinations (a AND b AND c) or (f AND d).
3. **Final default** applies if no conditions match.

### Systematic Fact Validation
- Explicitly verify all six email facts (a-f) against the email content:
  - a: Service failure reported?
  - b: Customer business impact?
  - c: No workaround available?
  - d: Explicit deadline stated?
  - e: Executive sender identified?
  - f: Urgent action requested?

### Executive Deadline Priority
- An explicit deadline from an executive sender (e AND d) always triggers P0, even if other factors (like business impact) are absent.

### Priority Decision Conditions
Evaluate conditions in this order:
1. **P0**: (a AND b) OR c → service failure affecting business or no workaround
2. **P1**: d AND e → deadline with executive sender
3. **P2**: f → urgent action requested
Default to **P3** if none match.

Key rules:
- Conditions are checked sequentially; first true condition determines priority
- e=true alone triggers P2 (Condition 3) unless overridden by earlier conditions
- f=true alone triggers P2 regardless of other facts
- c=true and d=true together trigger P0 (Condition 1)
- a=true, b=true, and c=false together trigger P1 (Condition 2)
- e=false blocks Condition 3 unless f=true

## Output format

Return the selected priority in the response format specified by the current task.

[Link to references/condition-mapping.md](references/condition-mapping.md) for detailed examples of fact-to-condition mappings. [Link to references/classification-evidence.md](references/classification-evidence.md) for explicit fact-to-condition mapping.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.


## File references/classification-evidence.md

```markdown
# Fact-to-Condition Mapping

## Condition 1 (P0)
- a AND b
- c

## Condition 2 (P1)
- d AND e

## Condition 3 (P2)
- f

## Default (P3)
- None of the above
```

## File references/condition-mapping.md

---
name: condition-mapping
description: Examples of how to map facts to conditions
---
# Condition Mapping Examples

## Critical Rule: Interdependent Fact Validation
When evaluating conditions:
- Check if d=1 requires f=1 or e=1 (P1 condition)
- Verify that 'usual schedule' requests explicitly set f=0
- Ensure each fact (a-f) is used exactly once across all three conditions

## Example Mapping
Condition 1: (a AND b) OR c → P0
Condition 2: d AND e → P1
Condition 3: f → P2
Default: P3

