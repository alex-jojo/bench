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

1. **Evaluate conditions in strict order**: Check (a AND b AND c) → P0 first, then (d AND f) → P1, then e → P2. Use the first true condition.
2. **Critical failure indicators**: If a (service fault), b (customer business affected), and c (no workaround) are all true, classify as P0 immediately.
3. **Systematically verify all six variables (a-f)** from the email text before applying conditions.
4. **Deadlines (d) and urgency (f)** are secondary unless higher-priority conditions fail.
5. **Executive sender (e)** alone triggers P2 only if no higher conditions match.
6. **Validation steps**: After submission, confirm conditions were evaluated in order, all facts were verified, and no assumptions were made about fact-priority mappings.

### Examples of Fact Combinations
- **P0**: (a=TRUE AND b=TRUE AND c=TRUE) (service failure, business affected, no workaround)
- **P1**: (d=TRUE AND f=TRUE) (explicit deadline + urgent request)
- **P2**: e=TRUE (executive sender) with no higher conditions matching
- **P3**: Default when none of the above apply (e.g., a=FALSE, b=FALSE, d=FALSE, f=FALSE)

### Key Exclusions
- **Exclude P0**: If (a=FALSE AND b=FALSE AND c=FALSE) or (f=FALSE)
- **Exclude P0/P1**: If (d=FALSE AND b=FALSE)

### P3 Case Examples
- Service failure (a=TRUE) + deadline (d=TRUE) without urgency (f=FALSE)
- No workaround (c=TRUE) + deadline (d=TRUE) without urgency (f=FALSE)
- Non-executive sender (e=FALSE) with standard processing request (f=FALSE)

### Condition Interaction Rules
- Urgency (f=TRUE) overrides deadline (d=TRUE) for higher priorities
- Deadline (d=TRUE) alone does not elevate priority unless paired with urgency or business impact (b=TRUE)

## Output format

Return the selected priority in the response format specified by the current task.

Before submitting, verify:
- Did you evaluate (a AND b AND c) → P0 first?
- Were d and f used only in the second condition (d AND f) → P1?
- Is e used exclusively in the third condition (e) → P2?
- Are all six facts (a-f) explicitly verified from the email text?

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
# Fact-to-Condition Mapping

Each fact (a-f) is used exactly once across three conditions:
- **Condition 1 (P0)**: (a AND b AND c)
- **Condition 2 (P1)**: (d AND f)
- **Condition 3 (P2)**: (e)

Default: P3

## Example Workflows
### Example 1: P0 Condition
Email contains: service failure (a=1), business affected (b=1), no workaround (c=1), deadline (d=0), non-urgent (f=0), non-executive (e=0)
Evaluation: (1 AND 1 AND 1) → TRUE → P0

### Example 2: P1 Condition
Email contains: explicit deadline (d=1), urgent request (f=1), service failure (a=0), business not affected (b=0), workaround available (c=1), non-executive (e=0)
Evaluation: (1 AND 1) → TRUE → P1

### Example 3: P2 Condition
Email contains: executive sender (e=1), no service failure (a=0), no deadline (d=0), no urgency (f=0), business not affected (b=0), workaround available (c=1)
Evaluation: e=1 → P2

### Example 4: Default P3
Email contains: no service failure (a=0), no deadline (d=0), no urgency (f=0), non-executive (e=0), business not affected (b=0), workaround available (c=1)
Evaluation: No conditions match → P3
```

