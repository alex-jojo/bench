---
name: HT-ht01-h12
description: |
  **Skill Induction for Instance H12** with condition evaluation reuse
---

# Skill Induction for Instance H12

## Purpose
Delegate condition evaluation to the shared atomic skill and apply Qinglan Hotel as the fallback selection when no higher-priority condition is triggered.

## When to Use
When the shared condition evaluation returns no applicable condition (all six facts a-f are false), requiring Qinglan Hotel as the default fallback.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first applicable condition]

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first applicable condition]
2. If the evaluation returns no applicable condition (all facts false), select Qinglan Hotel as the default
3. If any condition is triggered by the evaluation, apply the corresponding hotel rule from the shared evaluation result

## Verification
- Confirm the shared skill is called with correct itinerary inputs
- Validate Qinglan Hotel is selected only when the shared evaluation returns no condition
- Ensure no manual condition checks are performed locally

## Constraints / Guardrails
- Relies on shared skill to evaluate conditions in priority order (a > d > e > c > b > f)
- Requires all six facts (a-f) to be explicitly defined in the itinerary
- Cannot resolve hotel mappings, only applies Qinglan Hotel as fallback

## Output
**Qinglan Hotel** unless overridden by a higher-priority condition identified through the shared evaluation
