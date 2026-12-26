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

- Deadlines are considered present (d=1) if explicitly stated in the email, regardless of their temporal proximity (e.g., 'by November 10' counts even if the date is far in the future).
- Explicit requests for urgent action (f) override all other conditions and must be evaluated first in priority classification.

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

### Sequential Condition Evaluation
1. Evaluate conditions in strict order: Condition 1 → Condition 2 → Condition 3 → Default. Stop at the first matching condition.
2. Each condition uses 1-3 facts (a-f). A condition matches if its logical expression is true.
3. Verify all six Boolean variables (a-f) directly from the email text before applying conditions.

### Fact Dependency Rules
- **Executive sender (e)** alone does not justify P0 unless paired with other urgent facts.
- **Workaround availability (c)**: If true (no workaround exists), this increases urgency; if false (workaround exists), it reduces urgency.
- **Urgency request (f)**: Only true if the email explicitly demands "urgent" or "immediate" action. Phrases like "usual schedule" explicitly negate f.

### Step-by-Step Evaluation
1. Evaluate conditions in strict order (Condition 1 → Condition 2 → Condition 3)
2. For each condition, check if its logical combination of facts is true
3. If a condition is true, apply its corresponding priority and stop evaluation
4. If all conditions are false, apply the default priority

### Systematic Fact Evaluation
- Create a checklist to verify all six Boolean variables (a-f) before applying conditions:
  1. Service failure (a)?
  2. Business impact (b)?
  3. Workaround available (c)?
  4. Deadline present (d)?
  5. Executive sender (e)?
  6. Urgent request (f)?
- Explicit urgency (f) overrides deadlines (d) unless explicitly requested to follow usual schedule.

### Priority Conditions
Evaluate the following conditions in order:
1. If **f=true** (explicit urgent request), assign **P0** immediately. This overrides all other factors.
2. If **e=true** (executive sender) AND **(d=true OR c=true)** (deadline or no workaround), assign **P1**.
3. If **(a=true AND b=true AND c=true)** (service failure, business impact, no workaround), assign **P2**.
Default to **P3** if none apply.

### Example Condition Mapping
- **P0**: If **f=true** (urgent request), select P0 regardless of other factors (e.g., H05 shows f=true overrides d=true).
- **P1**: If **e=true** and **(d=true OR c=true)** (e.g., executive sender with deadline or no workaround), select P1.
- **P2**: If **(a=true AND b=true AND c=true)** (service failure with no workaround), select P2. For example, when c, d, e are true but a, b, f are false, P2 is correct (H05).

### Key Exclusions
- A deadline (d=true) alone does not elevate priority without f=true or e=true (e.g., H07: d=true with f/e false → P3).
- Executive sender (e=true) or no workaround (c=true) only influence priority when paired with urgency (f=true) or deadlines (d=true).

### Critical Rules
- Never assume condition structure from prior examples; strictly follow the task's specified rules
- Treat each condition as independent unless explicitly stated otherwise
- When multiple facts are present, evaluate their exact logical combination as defined in the task rules

### Checklist for Condition Evaluation
- [ ] Check if f=true → P0
- [ ] Check if (e AND (d OR c)) → P1
- [ ] Check if (a AND b AND c) → P2
- [ ] Default to P3 if none apply

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.

- See [classification-evidence](references/classification-evidence.md) for examples of urgency (f) precedence
- See [priority-mapping](references/priority-mapping.md) for explicit priority condition mappings


## File references/classification-evidence.md

---
name: classification-evidence
description: Examples of urgency (f) overriding other conditions
---
# Urgency (f) Precedence Examples

**Example 1:**
- f: true (explicit urgent request)
- b: false (no business impact)
- Result: P0 (urgency overrides absence of business impact)

**Example 2:**
- f: true (explicit urgent request)
- d: true (deadline present)
- Result: P0 (urgency takes precedence over deadline)

**Example 3:**
- c: true, d: true, e: false, f: false
- Result: P2 (no workaround with deadline triggers P2)

**Key Rule:** When f is true, it directly maps to P0 regardless of other conditions.

## File references/priority-mapping.md

---
name: priority-mapping
description: Explicit mapping of email facts to priority levels
---
# Priority Condition Mapping Table

| Priority | Conditions | Notes |
|--------|----------|-------|
| **P0** | f=true | Urgent request overrides all other factors |
| **P1** | e=true AND (d=true OR c=true) | Executive sender with deadline or no workaround |
| **P2** | a=true AND b=true AND c=true | Service failure with business impact and no workaround |
| **P3** | Default | No urgent factors present

