---
name: HT-ht03-h04
description: |
  Hotel selection for instance H04 using condition evaluation
---

# Hotel Selection for Instance H04

## Purpose
Select the appropriate hotel based on specific condition-hotel mappings, using a shared evaluation framework for ordered condition checks.

## When to Use
When processing a business trip itinerary for instance H04, where the lead guest arrives by train (condition b) and the stay includes three consecutive nights (condition c), requiring hotel selection that avoids Songting Hotel.

## Inputs / Expected Context
- A business trip itinerary with explicit values for conditions a-f.
- Instance-specific condition-hotel mappings:
  - Condition b (train arrival) → Yunbo Hotel
  - Condition c (three consecutive nights) → Hechuan Hotel
  - Condition e (first visit) → Qinglan Hotel
  - Condition f (group travel) → Songting Hotel (fallback)
  - Default → Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: hotel selection based on first true condition]
1. Pass the instance-specific condition-hotel mappings to the shared evaluation skill.
2. The shared skill evaluates conditions in order (a → b → c → d → e → f) and returns the hotel associated with the first true condition.

## Verification
- Confirm the shared skill evaluated conditions in the correct order (a → b → c → d → e → f).
- Verify that when both b and c are true, the selection excludes Songting Hotel and aligns with instance-specific mappings.

## Constraints / Guardrails
- Condition-hotel mappings must strictly follow instance-specific rules.
- The shared skill's default fallback (Qinglan Hotel) applies only when all conditions are false.

## Output
The hotel selected based on instance-specific condition-hotel mappings and the shared evaluation logic.
