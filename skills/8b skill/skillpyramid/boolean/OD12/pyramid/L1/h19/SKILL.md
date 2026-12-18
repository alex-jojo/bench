---
name: od-od12-h19
description: |
  Determine promotion for member app orders using sequential condition evaluation.
---

# Promotion Decision for Member App Orders

## Purpose
Identify the applicable promotion for a customer order by evaluating conditions in sequence using a shared atomic skill.

## When to Use
When determining promotions for orders where a member (b) placed the order through the app (c), with priority given to condition order over other facts.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined condition order prioritizing b and c for this specific promotion logic.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: evaluating promotion conditions | provides: sequential condition check]
2. If the shared skill returns "Double points" as the first true condition, apply this promotion.
3. If all conditions fail, default to "No promotion" as specified in the shared skill's workflow.

## Verification
Confirm that the shared skill correctly identifies "Double points" as the first true condition when b and c are true, and that "Free shipping" is excluded as per feedback.

## Constraints / Guardrails
- Relies on the shared skill's strict condition order enforcement.
- Assumes facts b and c are prioritized in the evaluation sequence for this promotion logic.
- Does not handle condition overrides from other facts (d, e, f) that might appear earlier in different contexts.

## Output
The promotion label "Double points" if conditions b and c are met first, otherwise "No promotion".
