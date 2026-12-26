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

### Priority Decision Order
1. **P0**: (e AND a) OR (a AND b) OR (d AND f) OR (d AND c) — Executive-driven service failure, critical service failure with business impact, urgent deadline, or deadline with no workaround
2. **P1**: (e AND c) — Executive sender with no workaround
3. **P2**: (b AND NOT f) OR (d AND NOT f) — Business impact without urgency, or deadline without urgency
4. **P3**: Default for all other combinations

### Critical Evaluation Workflow
1. Verify all six facts (a-f) explicitly in the email
2. Apply conditions in strict order: (e AND a) > (a AND b) > (d AND f) > (e AND c) > (b AND NOT f) > (d AND NOT f)
3. Executive sender (e=True) never overrides (e AND a) condition
4. Deadlines (d=True) require explicit urgency (f=True) or critical impact (a/b=True) to justify P0/P1
5. 'Follow usual schedule' instructions explicitly set f=False
6. Business impact (b=True) takes precedence over workarounds (c=True) when no urgency (f=False)
7. Default to P3 only when no conditions apply and no facts indicate urgency

### Key Prioritization Patterns
- **Executive-Driven Failures**: (e AND a) always triggers P0 regardless of other factors
- **Urgency Override**: f=True takes precedence over a, b, c, d, or e
- **Deadline Context**: d=True alone does not justify P0; must be paired with f=True or a/b=True
- **Customer Impact First**: When b=True and f=False, prioritize based on business impact over workarounds (c=True)
- **Avoid Assumptions**: Never infer deadlines (d=True) from vague language; only use explicit deadlines
- **P2 Default**: Used for ambiguous cases with no matching conditions or urgency signals

For reference, see [classification-evidence.md](references/classification-evidence.md) for example emails and their priority mappings based on these rules.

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

## Example Priority Mappings
1. **P0**: 'Urgent: Fix service outage by 10 AM' (f=true, d=true, a=true)
2. **P1**: 'Deadline: Report by Friday' (d=true, a=false)
3. **P2**: 'Business impact: Payment delay affects operations' (b=true, c=false)
4. **P3**: 'Routine follow-up' (all facts false)

