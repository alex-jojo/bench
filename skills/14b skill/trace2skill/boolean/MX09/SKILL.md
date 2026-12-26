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
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present (any explicit date/time statement) and d=0 when absent. Deadlines at any temporal distance count as present; do not compare the number of hours. The presence of any explicit deadline statement (e.g., 'delivery must be completed by 09:00 on November 10') satisfies d=1 regardless of proximity. Note: Deadlines trigger Condition 2 unconditionally. Proximity to the deadline does not affect this rule.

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

### Condition Evaluation Rules
1. **Strict Evaluation Order**: Conditions must be checked in this sequence:
   - **Condition 1 (P0)**: (a AND b AND c) → Service failure, business impact, and no workaround
   - **Condition 2 (P1)**: (d AND f) → Deadline and explicit urgency request
   - **Condition 3 (P2)**: (e) → Executive sender
   - **Default (P3)**: No conditions match
2. **Deadline Handling**: Any explicit deadline (d=true) is treated as present regardless of temporal proximity. Do not compare numerical values (e.g., 6h vs 72h).
3. **Urgency Override**: A request to 'follow usual schedule' sets f=false, but does not negate higher priority conditions. Always evaluate conditions mechanically before interpreting narrative language.

### Fact Verification Checklist
1. Explicitly confirm each of the six Boolean facts (a-f) from the email text:
   - a: Service failure mentioned
   - b: Customer business impact stated
   - c: No workaround availability declared
   - d: Explicit deadline mentioned (any timeframe)
   - e: Executive sender identified
   - f: Urgent/immediate action requested
2. For fact c (no workaround), explicitly check for mentions of workarounds.
3. For fact f (urgent request), verify against explicit requests for urgency vs. usual schedule requests.

### Key Priority Patterns
- **P1 Exception**: When e (executive sender) AND b (business impact) AND d (deadline) are true, but f (urgent request) is false (e.g., 'follow usual schedule'), classify as P1. Confirmed correct in H15.
- **P0 Exclusion**: Presence of c=false (workaround available) OR f=false (non-urgent request) blocks P0, even with a deadline or business impact.
- **d+f → P2**: When both deadline (d) and urgency (f) are explicitly stated, classify as P2 regardless of other factors. Verified in success record H13.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
