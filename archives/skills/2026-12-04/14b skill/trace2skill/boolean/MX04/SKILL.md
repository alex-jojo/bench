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

The current task concerns one complete email. Always evaluate conditions in strict sequence (P0 → P1 → P2 → P3) and confirm no matches before defaulting to P3.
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

### Unified Classification Guidance
1. **Boolean Fact Extraction Checklist**:
   - `a`: Service failure reported? (e.g., "system outage")
   - `b`: Customer business affected? (e.g., "production halted")
   - `c`: No workaround available? (e.g., "no alternative solution")
   - `d`: Explicit deadline stated? (e.g., "must be resolved by 48 hours")
   - `e`: Executive sender? (e.g., "sent by CTO")
   - `f`: Urgent/immediate action requested? (e.g., "please resolve immediately")

2. **Strict Condition Evaluation Order**:
   - **Condition 1**: (a AND b AND c) → **P0** (Service failure + business impact + no workaround)
   - **Condition 2**: (d AND e) OR (b AND c) → **P1** (Deadline + executive OR business impact + no workaround)
   - **Condition 3**: (e OR f) → **P2** (Executive sender OR explicit urgency request)
   - **Default**: **P3** if none match

3. **Priority Rules**:
   - **Executive Urgency**: (e AND f) → **P1** immediately
   - **Impact Check**: (b AND c AND f) → **P1** (not P0)
   - **Deadline Neutrality**: Absence of d does not lower priority if e/f are present

4. **Validation Guidelines**:
   - Evaluate conditions in strict sequence; stop at first match
   - Standalone facts (e.g., d or c) require contextual validation (e.g., d must be paired with e/f/b to trigger P1)
   - Map Boolean variables explicitly: e.g., 'deadline mentioned' → d=true
   - Default to **P3** only when no conditions are met

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
