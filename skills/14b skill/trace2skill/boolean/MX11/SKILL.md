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
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines of any duration count as present. Note: Explicit urgency requests (fact f) take precedence over deadlines in priority determination.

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

### Classification Process
1. **Verify all six email facts objectively**: Create a checklist of a-f and explicitly mark each as true/false based on the email text. For example, if the email states 'service is running normally,' explicitly mark a=false.
2. **Evaluate conditions in strict order**: Check each of the three ordered conditions sequentially. Use the first matching condition; skip subsequent conditions if an earlier one matches. Conditions must be evaluated in the exact sequence defined by the policy.
3. **Prioritize urgency indicators explicitly**: When both f (urgent request) and d (deadline) are true, especially with b (business impact), these must trigger the highest priority (P0) through the first matching condition. Explicit urgency requests (f) take precedence over deadlines in priority determination.
4. **Critical fact combinations**: The combination (a AND b AND c) always maps to P0 and must be checked first. This represents service failure, business impact, and no workaround.
5. **Condition relevance**: The sender's role (e) and explicit urgency requests (f) are only relevant if they appear in the defined conditions. Never assume they independently justify P0.
6. **Feedback-based inference**: When feedback indicates an incorrect submission, treat it as evidence to reverse-engineer the policy's condition logic rather than assuming direct fact-to-priority mappings.
7. **Fact validation**: Systematically cross-check a-f against the conditions. Never assume any fact is irrelevant.

### Decision Conditions
The three ordered conditions and default are:
1. (c AND d) → P0 (e.g., no workaround + explicit deadline)
2. (b AND f) → P1 (business affected + urgent request)
3. (a OR e) → P2 (service failure OR executive sender)
Default: P3 (no matching conditions)

Each fact (a-f) is used exactly once across the conditions. Conditions are evaluated in order; the first true condition determines the priority. Non-matching facts do not override higher-priority conditions.

### Critical Workflow Steps
1. Parse the email for all six facts (a-f)
2. Evaluate conditions in strict order (highest priority first)
3. Submit the first matching condition's priority
4. Do not infer unstated rules (e.g., deadline proximity, sender title beyond e=executive)

### Example Fact Combinations
- When both **f=true** (urgent request) and **c=true** (no workaround) are present, prioritize **P1**.
- When **d=true** (deadline) and **f=true** (urgent request) are present, classify as **P0** immediately.
- If **c=true** (no workaround) and **d=true** (deadline) are present, prioritize higher urgency (P0/P1) based on additional factors like **f**.
- An explicit urgent request (**f=true**) from a non-executive (**e=false**) still warrants **P0** classification if service failure (**a=true**) or business impact (**b=true**) is present.

### Executive Urgency Override
When e=true (executive sender) and f=true (explicit urgent request), and all other variables (a,b,c,d) are false, classify as P2. This combination overrides non-urgent conditions.

Example: If a=service fault, b=customer impact, c=no workaround, and e=executive sender are all true, but d=deadline and f=urgent request are false, submit P2. This combination triggers the default branch after evaluating conditions that require d or f to be true for higher priorities.

### Training Example
In instance H09: email had (d=1, e=1, f=1) → P2 was correct. This confirms f takes precedence over d and e. When f is present, always assign P2 unless a higher priority condition is explicitly met.

## Output format

Return the selected priority in the response format specified by the current task.

# Shared public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=an explicit completion deadline, e=executive sender, f=an explicit request for urgent or immediate action. Each is true or false.
A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.
An instance has three ordered conditions. Use the first matching condition; otherwise use the default branch. Across these four branches, each of P0, P1, P2, P3 occurs exactly once. The actual label assignment must be inferred from supplied evidence, or read from the supplied policy in the given-rules condition. P0 is most urgent; P3 is least urgent.
Across the three conditions, each of a through f occurs exactly once. Each condition uses one to three variables. Allowed conditions are one variable, AND of two or three variables, OR of two or three variables, or AND of two variables OR the third variable. AND has precedence over OR. No negation, nested parentheses, counts, weights, or numeric thresholds are used.
Training records may contain correct and incorrect submissions. The terminal feedback records correctness: true confirms the submitted priority; false excludes only that submitted priority and does not reveal the correct priority.
Each test is a fresh independent one-output session. Classify only its current email; submission ends the task. Do not carry feedback or history from a different test or instance.
