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
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines of any duration count as present, but **explicit instructions to follow the usual schedule (negating f) override deadline urgency**. Do not compare the number of hours.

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

### Priority Decision Conditions

Apply these ordered conditions to classify emails:

1. **P0**: (a AND b AND c) - Service failure, business impact, and no workaround available require highest urgency.
2. **P1**: (d AND e) - Explicit deadline with executive sender triggers P1.
3. **P2**: (f) - Explicit urgent or immediate request (regardless of other factors) triggers P2.
Default: **P3** - No urgent factors present.

### Key Rules
- **Urgency Override**: A 'follow usual schedule' request explicitly sets f=false, preventing escalation.
- **Workaround Impact**: If a workaround exists (c=true), it neutralizes service failure (a) and business impact (b) for P0/P1.
- **Executive Sender**: e alone does not trigger urgency without additional factors (e.g., d or f).
- **Condition Order**: Check f → evaluate (d AND e) → assess (a, b, c) combination.

### Priority Evaluation Order
1. **First check**: If the email contains an explicit request for urgent/immediate action (f=true), assign P2 immediately.
2. **Second check**: If a service failure (a=true) AND customer business affected (b=true) AND no workaround (c=true), assign P0.
3. **Third check**: If a deadline is explicitly stated (d=true) AND customer business affected (b=true), assign P1.
4. **Default**: All other cases get P3.

### Critical Fact Verification Checklist
1. **Explicit scheduling instructions**: Always verify if the email contains a request to 'follow the usual schedule' or similar phrasing, which directly negates fact f (explicit urgent request).
2. **All six Boolean variables**: Systematically confirm the truth values of a-f before applying conditions. Use the email's exact text to determine f (e.g., 'urgent' = true, 'usual schedule' = false).
3. **Condition evaluation order**: Follow the three ordered conditions strictly. Do not assume deadline (d) or workaround (c) override other factors unless explicitly defined in the task structure.

### Fact Interpretation Rules
- **Workaround status (c)**: Only consider explicit statements like 'no workaround available' or 'alternative solution exists'.
- **Urgency (f)**: Any explicit request for 'urgent', 'immediate', or 'asap' action triggers f=true, regardless of other factors.
- **Service status (a)**: Explicitly verify by scanning for statements about service status (e.g., 'service running normally' = a=false). Do not assume service failure without explicit confirmation.
- **Urgency override**: When an email explicitly instructs to follow the usual schedule (making f=false), deadline presence (d=true) alone cannot justify urgent prioritization. This must be explicitly checked before applying any conditions.

### Reference Material
For detailed examples of how facts map to conditions, see [classification-evidence.md](references/classification-evidence.md). This reference contains explicit examples of how each fact combination triggers specific priority levels.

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

```markdown
# Fact-to-Condition Mapping Examples

## Condition 1 (P0):
- a AND b AND c (service failure + business impact + no workaround)
- Example: Email states system outage (a=true), customer cannot ship products (b=true), and no workaround exists (c=true)

## Condition 2 (P1):
- d AND e (explicit deadline + executive sender)
- Example: Executive (e=true) with 24-hour deadline (d=true)

## Condition 3 (P2):
- f (explicit urgent request)
- Example: Email explicitly requests 'urgent action' (f=true)

## Default (P3):
- None of the above conditions met
```

