---
name: HT-ht12-h02
description: |
  Hotel selection logic with prioritized condition evaluation using condition priority enforcement
---

# Hotel Selection with Condition Prioritization

## Purpose
Select appropriate hotel based on trip conditions using a condition priority enforcement framework

## When to Use
When determining hotel selection for business trips with prioritized condition-checking requirements

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule
- Travel method to destination
- Stay duration
- Visitor status
- Group size
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: condition checking required | provides: priority evaluation]
2. Use the priority evaluation result to determine hotel:
   - If condition a (meeting before 09:00) is true → Songting Hotel
   - If condition b (train intercity leg) is true → Yunbo Hotel
   - If condition c (three consecutive nights) is true → Hechuan Hotel
   - Default: Qinglan Hotel

## Verification
Confirm hotel selection matches the first true condition in the a → b → c priority sequence as determined by the priority evaluation

## Constraints / Guardrails
- Strict adherence to a > b > c priority order
- Must use condition-priority-enforcement for priority determination
- Cannot override hotel mappings defined in the priority enforcement skill

## Output
Selected hotel name from {Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel}
