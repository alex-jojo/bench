---
name: od-od02-h06
description: |
  Applies "Double points" promotion using shared condition evaluation framework
---

# Double Points Promotion Logic

## Purpose
Applies the "Double points" promotion when specific conditions are met, leveraging a shared condition evaluation framework.

## When to Use
When determining promotions for customers with membership status and weekend orders.

## Inputs / Expected Context
- b: Membership status
- f: Weekend order placement
- All six facts (a, b, c, d, e, f) for complete evaluation

## Workflow
1. [reuse skill: condition-evaluation-order | when: checking conditions | provides: ordered condition checks]
2. If the first true condition is b (membership) or f (weekend), apply "Double points" promotion
3. If no conditions are met, apply "No promotion" default

## Verification
Confirm condition evaluation delegates to shared framework. Validate "Double points" is applied when b or f conditions are met.

## Constraints / Guardrails
- Relies on shared condition evaluation framework
- Cannot modify condition prioritization
- Requires all facts for accurate promotion mapping
- "Double points" is explicitly tied to b and f in this context

## Output
[reuse skill: condition-evaluation-order | when: condition evaluation needed | provides: ordered condition checks]
