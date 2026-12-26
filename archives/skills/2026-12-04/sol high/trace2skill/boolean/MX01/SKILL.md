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
When inferring the policy, retain every allowed policy consistent with this instance's supplied ground-truth labels and explicit terminal feedback. Pair each submission with its own observation: `true` requires the policy to predict the submitted label, while `false` requires it to predict a different label. A submission without explicit feedback is not a confirmed label. A confirmation alone does not identify the branch taken, establish that a single fact is sufficient, or label another email. A rejection alone does not reveal the correct label, the branch taken, or the cause of the error.
Distinguish an observed fact-label combination from an inferred rule. State the evidence scope and unresolved uncertainty; do not invent unobserved decision boundaries or complete rules for unsupported categories.
During induction, use only the supplied training evidence from this instance. When applying the skill, classify the new email from its own facts using the learned conditions. Do not mix conventions across instances or import a generic urgency policy.
Preserve the stated provenance of the records; do not describe synthetic demonstrations as actual model rollouts.
Write the skill in English.

## Classification guidance

1. Read the complete email and determine `a`–`f` independently. Do not infer business impact (`b`) or lack of a workaround (`c`) from a service failure (`a`). Customer work can be blocked even when the service is normal or a workaround is available. An available workaround makes `c=0`; lack of one does not establish a fault or business impact.
2. Determine executive status (`e`) from the sender's role or title. Any explicit completion deadline sets `d=1`, however near or far. Set `f=1` only for an explicit request for urgent or immediate action; such a request can occur during normal service with no business impact and does not by itself set `d=1`. A request to follow the usual schedule makes `f=0`, even if acknowledgment is requested, a deadline is near, work is blocked, or no workaround exists. Do not infer urgency from executive status.
3. Apply a supplied policy directly; otherwise evaluate every retained policy. For each policy, take the first true condition, or the default if none is true, and verify the label assigned to that branch. Do not substitute perceived severity or any individual fact for the policy's label mapping.
4. If the retained policies agree on this email's label, submit it even if the full policy remains unresolved. If they disagree, choose one of their predicted labels without treating it as confirmed. Return exactly one priority in the required format.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
