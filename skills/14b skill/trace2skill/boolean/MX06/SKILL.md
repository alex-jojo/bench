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

### Critical Fact Handling
- **Executive sender (e=true)** always elevates priority to P0 or P1, regardless of other factors.
- **Deadline (d=true)** requires P1 if no workaround (c=true), else P2.
- **Customer impact (b=false)** does not justify P3 if e=true or d=true.

### Critical Fact Verification
When evaluating email content, explicitly check for:
- Service status (a) through explicit statements about system health
- Workaround availability (c) through explicit mentions of alternative solutions
- Urgency requests (f) while considering requests to follow usual schedules

Note: Explicit urgency requests (fact f) must be treated as critical triggers for P0 classification, even if other conditions are also present.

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

### Priority Rules and Decision Order
1. **Executive Urgency Override**: If both e (executive sender) and f (explicit urgent request) are true, assign **P0 immediately**. This takes precedence over all other conditions.
2. **Service Disruption Priority**: When e (executive sender) is true and c (no workaround) is true, prioritize **P0** unless a later condition explicitly overrides it.
3. **Impact + No Workaround**: If both b (customer business affected) and c (no workaround) are true, assign **P1**.
4. **Non-Urgent Requests**: If f (explicit urgent request) is false (e.g., request to follow usual schedule), prioritize **P1** unless higher urgency conditions apply.
5. **Avoid False P0**: If d (deadline) is false AND e (executive sender) is false, avoid classifying as **P0**.

### Systematic Evaluation
- **Evaluate Conditions in Strict Order**: Check each condition sequentially and select the first matching priority. Do not evaluate non-relevant facts unless required by conditions.
- **Service Status De-escalation**: If a (service fault) and b (business impact) are false, and c (no workaround) is false, reduce urgency to P2/P3 unless other conditions (e.g., executive requests) apply.
- **Deadline vs Urgency**: A stated deadline (d=true) increases urgency but does not override an explicit urgent request (f=true). When both d and f are present, follow the condition explicitly including f as a standalone trigger (typically P2).
- **Schedule Adherence**: If the email requests to follow the usual schedule, set f (urgent request) to false regardless of other factors like e being true.

### Fact Evaluation Process
1. Explicitly verify each of the six Boolean facts (a-f) against the email content
2. Document each fact's truth value (true/false) before applying conditions
3. Pay special attention to explicit statements about service status (a), workaround availability (c), and urgency requests (f)

1. **Check for explicit urgency (f) first**: If the email contains an explicit request for urgent or immediate action (f=true), prioritize P0 unless contradicted by higher-order rules.
2. **Executive sender (e) amplifies urgency**: When e=true (executive sender) and combined with f=true, this strongly indicates P0. Even without f, e=true should elevate priority consideration.
3. **Systematic condition evaluation**: Always verify all conditions in sequence, starting with f, then e, then other factors. Use the first matching condition to determine priority.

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

## Condition Evaluation Order and Urgency

1. **Strict Sequential Evaluation**: Always check conditions in the exact order defined. Apply the first true condition immediately and stop further evaluation.
2. **Urgency Priority**: If fact f (explicit urgent request) is true, prioritize it over other conditions. This triggers the highest applicable priority regardless of other factors.
3. **Deadline Validation**: When evaluating condition 2 ((b AND c) OR d), explicitly confirm the presence of any stated deadline (d=1) even if the deadline is far in the future.
4. **Default Validation**: Only apply the default (P3) when all three conditions are definitively false after full evaluation.

### Condition Evaluation Rules
1. Evaluate conditions **in strict sequence** as defined by the task structure. Do not prioritize individual facts (e.g., e=TRUE) unless they appear in the first-matching condition.
2. Create a checklist of all six email facts (a-f) and cross-reference them against the conditions explicitly. This prevents misreading or misinterpreting any fact during classification.
3. Infer the correct priority mapping by analyzing how each condition's truth value determines the final classification. Recognize that the three conditions and default collectively map to P0-P3 in the organization's policy.