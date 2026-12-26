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

### Verification Checklist
- [ ] Confirm service failure (a) explicitly stated
- [ ] Verify customer impact (b) is business-critical
- [ ] Check for workaround existence (c) explicitly
- [ ] Identify any explicit deadline (d) with timeframe
- [ ] Confirm executive sender (e) via title/role
- [ ] Validate urgent action request (f) explicitly

### Critical Evaluation Rules
1. **Urgency override check**: If the email explicitly requests 'follow usual schedule' or similar phrasing, set f=false immediately regardless of other factors.
2. **Condition order discipline**: Evaluate conditions strictly in the predefined sequence. Do not prioritize individual facts (like e=true) over the structured hierarchy.
3. **Deadline validation**: Only trigger condition d if the email explicitly states a completion deadline (e.g., 'must be resolved by 3/15'). A mere mention of a date without deadline context does not satisfy d=true.

### Workflow Steps
1. Evaluate conditions in the specified order, not by perceived urgency.
2. For P0, verify service failure (a) is true before considering other factors.
3. An explicit urgency request (f) alone does not qualify for P0 unless combined with required conditions like a or d.
4. Always validate all factors for the priority level before assignment.
5. Document assumptions explicitly when condition relationships are ambiguous.

### Executive Sender Handling
- When e=true (executive sender), prioritize this fact as a primary trigger for higher urgency.
- Look for explicit urgency requests (fact f) or deadlines (fact d).
- Note: Executive status often overrides standard priority rules but must still follow the organization's condition order.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.


## Classification guidance

## Classification guidance

### Fact Validation & Evaluation Protocol
1. **Validate all six Boolean facts (a-f) explicitly** from the email text:
   - a: Service failure reported
   - b: Customer business affected
   - c: No workaround available
   - d: Explicit deadline stated
   - e: Executive sender
   - f: Urgent action requested
   - *Note: A request to follow the usual schedule makes f=false even if a deadline is near.*

2. **Evaluate conditions in strict sequence** (Condition 1 → Condition 2 → Condition 3). Stop at the first matching condition; do not skip or reorder.

### Priority Assignment Rules
- **P0**: (e=true AND f=true) → Executive sender with urgent request
- **P1**: (a=true AND b=true AND c=true) → Service failure, business impact, no workaround
- **P2**: (d=true) → Explicit deadline stated
- **P3**: Default when no conditions match

### Key Considerations
- Each condition uses unique facts (a-f) exactly once across the three conditions.
- Default to P3 only after confirming all three conditions are false.
- An explicit deadline (d=true) triggers P2 unless overridden by higher-priority conditions.
- Executive sender (e=true) must be combined with urgent request (f=true) to trigger P0 or P1.

- [condition-evaluation](references/condition-evaluation.md)

- [executive-sender](references/executive-sender.md)

- [urgency-disclaimer](references/urgency-disclaimer.md)

## File references/condition-evaluation.md

## Condition Evaluation Examples
### P0 Conditions
- (e AND f) → Executive sender with urgent request

### P1 Conditions
- (a AND b AND c) → Service failure, business impact, no workaround

### P2 Conditions
- (d) → Explicit deadline stated

### Default (P3)
- None of the above conditions met

## File references/executive-sender.md

## Executive Sender Handling Guide
When fact e=true (sender is executive):
1. Immediately consider P0/P1 priority unless contradicted by other facts
2. Look for explicit urgency requests (fact f) or deadlines (fact d)
3. Note: Executive status often overrides standard priority rules but must still follow the organization's condition order

## File references/urgency-disclaimer.md

## Urgency Disclaimer Interpretation Guide
When evaluating fact f:
1. Explicit requests for 'urgent' or 'immediate' action set f=true
2. Statements like 'follow usual schedule' or 'no urgency' explicitly set f=false
3. Do not assume urgency based on deadlines (fact d) or business impact (fact b) if f is explicitly false

