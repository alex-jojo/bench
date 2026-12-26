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

Note: The phrase 'follow the usual schedule' explicitly sets f=0 (non-urgent), even if a deadline exists. This must be explicitly checked when evaluating conditions.
Clarify deadline handling: Any explicit deadline (d=1) is treated equally regardless of time frame (e.g., 6 hours vs. 72 hours). Do not compare numerical values.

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

### Fact Verification Checklist
1. **a (service fault):** Confirm email explicitly reports a service failure
2. **b (business affected):** Verify customer operations are impacted
3. **c (no workaround):** Check for explicit workaround availability statements
4. **d (deadline):** Identify any stated completion deadline (any timeframe counts)
5. **e (executive sender):** Confirm sender is an executive
6. **f (urgent request):** Look for explicit urgency requests; 'follow usual schedule' explicitly sets f=false

### Priority Mapping
- **Condition 1 (P0):** (f) → Highest urgency for explicit urgent requests
- **Condition 2 (P1):** (a AND b AND c) → Critical service failure with business impact and no workaround
- **Condition 3 (P2):** (d AND e) → Executive deadlines require immediate attention
- **Default (P3):** Apply only if all conditions are false

### Validation Steps
1. Parse the email to determine truth values for all six facts (a-f)
2. Evaluate conditions in strict order:
   a. Check if f=true (Condition 1)
   b. Check if a, b, and c are all true (Condition 2)
   c. Check if d and e are both true (Condition 3)
3. Use the first matching condition; if none match, apply default
4. Explicitly verify c's status (workaround availability) before applying conditions requiring c=true
5. Never assume default priority (P3) without confirming all conditions are false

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

### Critical Evaluation Workflow
1. **Sequential Condition Check**: Evaluate the three ordered conditions in sequence. Only use the first matching condition.
2. **Combination Requirement**: No single fact (a-f) directly maps to a priority. Each priority depends on specific fact combinations across conditions.
3. **Default Branch**: If no conditions match, use the default priority (P3 unless policy specifies otherwise).
4. **Deadline vs Urgency**: Explicit deadlines (d=true) are distinct from urgent requests (f=true). A request to follow the usual schedule (f=false) negates urgency even with d=true or e=true.

### Condition Evaluation Order
1. **Condition 1**: (f) → P0 (Urgent request overrides all other factors)
2. **Condition 2**: (a AND b AND c) → P1 (Critical service failure with business impact and no workaround)
3. **Condition 3**: (d AND e) → P2 (Executive deadline)
4. **Default**: P3 (No conditions match)

### Key Clarifications
- Executive sender (e) only affects priority when combined with deadlines (d) in Condition 3.
- 'Follow the usual schedule' explicitly sets f=0, overriding urgency from deadlines or requests.
- Validate all required facts for each condition before proceeding to the next.