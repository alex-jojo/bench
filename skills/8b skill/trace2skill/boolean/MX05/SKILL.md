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
1. **Verify all six facts (a-f)** explicitly from the email content.
2. **Check conditions in order**: 
   - **P0**: (f=true) OR (e=true AND f=true) OR (a=true AND b=true) OR (d=true AND c=true)
   - **P1**: (f=true AND c=true) OR (d=true AND NOT e) OR (a=true OR b=true) AND (d=false OR c=false)
   - **P2**: (d=true) AND (a=false AND b=false AND c=false) OR (e=true AND NOT d)
   - **P3**: Default (no conditions met)
3. **Critical rules**: 
   - Urgent requests (f=true) **override deadlines (d=true)** unless a workaround exists (c=true)
   - Executives (e=true) require explicit urgency (f=true) to override usual schedules
   - Workarounds (c=true) increase urgency but do not override P0/P1 triggers
   - Always evaluate conditions sequentially; first true condition determines priority

### Priority Evaluation Protocol
1. **Check explicit urgency (f) first**: Verify urgent requests (e.g., 'act immediately') before evaluating other conditions. 'Follow usual schedule' explicitly negates f.
2. **Executive override (e) next**: If sender is executive (e=True) and f=False, prioritize P0 regardless of other factors.
3. **Deadline (d) evaluation**: If no higher-priority conditions, check for explicit deadlines (d=True). Deadlines alone do not trigger P0 unless paired with f or e.
4. **Service impact (a/b) check**: If no higher-priority conditions, assess service failure (a) or business impact (b) for P2.
5. **Fact verification**: Cross-check all six facts (a-f) verbatim against the email. Assume false for unstated facts (e.g., service failure requires explicit confirmation).

### Key Validation Rules
- Executive urgency (e=true) overrides deadlines (d=true) but not service failures (a=true)
- Service failures with business impact (a=true AND b=true) take precedence over deadlines
- Always verify fact extraction before applying rules
- Use the [classification-evidence.md](references/classification-evidence.md) reference for condition interactions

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

## Classification Evidence Examples
### Case 1: Urgent Request Over Deadline
- **Email**: 'Please resolve immediately by 5 PM today.'
- **Facts**: f=true, d=true, a=false, b=false.
- **Priority**: P0 (urgent request overrides deadline).

### Case 2: Service Failure with Business Impact
- **Email**: 'Service outage is blocking production.'
- **Facts**: a=true, b=true, c=true, d=false.
- **Priority**: P1 (critical service failure affecting business).

### Case 3: Deadline-Driven Priority
- **Email**: 'Final delivery due by 3 PM tomorrow.'
- **Facts**: d=true, f=false, a=false, b=false.
- **Priority**: P2 (deadline present but no urgent request).

