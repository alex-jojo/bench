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

If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines of any duration count as present. Note: presence of a workaround (c=false) with customer impact (b=true) reduces priority to P2, and absence of both deadline (d=false) and urgency request (f=false) defaults to P3 unless overridden.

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

1. **Evaluate conditions in strict sequence**: Always check (a AND c) → P0 first, then (d AND e) → P1, then (b OR f) → P2, with P3 as default.
2. **Check for urgency in context**: An explicit urgent request (f=true) only influences priority when no higher conditions are met. 'Follow usual schedule' explicitly sets f=false.
3. **Verify all six email facts**: Confirm a-f values before classification to avoid missing critical combinations.

### Fact Extraction Checklist
- [ ] a=service fault (is there a reported failure?)
- [ ] b=customer business affected (is operational impact stated?)
- [ ] c=no available alternative (are workarounds explicitly ruled out?)
- [ ] d=explicit deadline (is a completion time specified?)
- [ ] e=executive sender (is the sender an executive?)
- [ ] f=urgent request (does the email demand immediate action? 'Follow usual schedule' negates this)

### Evaluation Workflow
1. Identify all six email facts (a-f) explicitly stated in the email
2. Evaluate conditions in strict order:
   a. Check if (a AND c) → assign P0
   b. Check if (d AND e) → assign P1
   c. Check if (b OR f) → assign P2
3. Stop at the first matching condition
4. Explicitly verify negating statements (e.g., 'follow usual schedule' sets f=false)
5. Use the reference guide for condition-variable mapping when uncertain

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

- [condition-variable mapping guide](references/condition-mapping.md)


## File references/condition-mapping.md

```markdown
# Condition-Variable Mapping Guide

## Condition 1 (P0)
Combination: a AND c
- a: Service failure
- c: No workaround

## Condition 2 (P1)
Combination: d AND e
- d: Explicit deadline
- e: Executive sender

## Condition 3 (P2)
Combination: b OR f
- b: Customer business affected
- f: Urgent request (only if not negated by 'usual schedule')

## Default (P3)
No conditions match

## Special Notes
- 'Follow usual schedule' explicitly sets f=false
- Deadlines of any duration count as present
- Conditions must be evaluated in exact order
```

