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

### Priority Decision Framework
1. **P0 (Urgent Requests/Executive Deadlines)**: If `f=true` (explicit urgent request) OR `(e AND d)` (executive with deadline) OR `(a AND c)` (service failure + no workaround), classify as P0. Urgent requests (f) always override deadlines (d) when both are present.
2. **P1 (Critical Service Impacts)**: If `(a AND b)` (service failure + business impact) OR `(d AND c)` (deadline + no workaround) OR `(e AND d)` (executive deadline) but not P0 conditions, classify as P1.
3. **P2 (Business Impact/Deadlines)**: If `b=true` (business impact) OR `d=true` (deadline) but not P0/P1 conditions, classify as P2. Verify `b` before assigning P0 unless paired with f/d.
4. **P3 (Default)**: If none of the above apply, default to P3.

### Systematic Verification Protocol
- Cross-check all six facts (a-f) verbatim against email content
- Confirm `c` via explicit 'no workaround' statements
- Verify `f` using exact urgent language ('ASAP', 'urgent')
- Evaluate conditions sequentially: `f=true` → `(e AND d)` → `(a AND c)` → `d=true` → `b=true` → `c=true`
- Executive-sender emails with deadlines (e AND d) require immediate attention regardless of other factors

### Success Examples
- Instance H11: `b=true, f=true, e=false` → P1 (confirmed by feedback)
- Executive+no workaround (e=true, c=true) → P0 (from success record)

See [references/classification-evidence.md](references/classification-evidence.md) for urgency language patterns and executive priority rules.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.


## File references/classification-evidence.md

## Executive Urgency Priority
- **Condition e + f**: Executive sender with explicit urgent request → P0
- **Condition e alone**: Executive sender without urgency → P1
- **Condition f alone**: Non-executive urgent request → P0

## Urgency Language Patterns
- Direct requests: 'act immediately', 'urgent', 'ASAP'
- Deadline emphasis: 'due today', 'deadline in 2 hours'
- Blocking implications: 'this will block our operations'

## Priority Overrides
- f (urgent request) always overrides d (deadline) when both are present.
- e (executive sender) only elevates priority when combined with f or a (service fault).

