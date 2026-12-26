---
name: priority-evaluation-hierarchy
description: |
  High-level framework for determining email priority based on hierarchical condition evaluation.
---

# Priority Evaluation Hierarchy

## Purpose
Define the structured sequence of condition checks to assign priority levels (P0-P3) to service-related emails, with executive sender (e) and urgency (f) as modifiers within the hierarchy.

## When to Use
When evaluating the urgency of an email containing service-related facts (a-f) to determine appropriate priority levels.

## Inputs / Expected Context
- Email content with potential service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgency request (f).

## Workflow
1. **Primary Condition 1**: If (a AND b) is true → Assign **P0** (highest priority).
2. **Primary Condition 2**: If (c AND d) is true → Assign **P1**.
3. **Primary Condition 3**: If (d OR f) is true → Assign **P2**.
4. **Default**: If none apply → Assign **P3** (lowest priority).
5. **Modifier Evaluation**:
   - Executive sender (e) may elevate urgency in specific contexts (e.g., e + f → P2 in H07).
   - Urgency request (f) escalates priority when applicable (e.g., d OR f → P2 in H04).

## Verification
Confirm priority matches the first true condition in the evaluation sequence, with executive sender (e) and urgency (f) influencing condition interpretation without overriding the primary hierarchy.

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence.
- Executive sender (e) and urgency (f) modify but do not override the primary condition hierarchy.
- Default to P3 only when no conditions are met.

## Output
Assigned priority level (P0-P3) based on the hierarchical evaluation framework.
