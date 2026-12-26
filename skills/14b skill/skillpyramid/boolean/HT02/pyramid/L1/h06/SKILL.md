---
name: ht-ht02-h06
description: |
  Select hotel based on condition b (train arrival) and instance-specific mappings using core evaluation logic
---

# Hotel Selection for Instance H06

## Purpose
Determine the correct contract hotel for a business trip by delegating condition evaluation to the core sequential evaluation logic and applying instance-specific hotel mappings for this scenario.

## When to Use
When processing a trip itinerary where the lead guest arrives via train (condition b = true) and the first true condition in the evaluation sequence is b.

## Inputs / Expected Context
- Boolean status of conditions a-f (meeting time, intercity transport, nights, arrival time, first visit, group size)
- Instance-specific hotel mappings for conditions (managed by this skill)
- [reuse skill: core-condition-evaluation-logic | when: evaluating conditions a→f in order | provides: first true condition identifier]

## Workflow
1. Delegate condition evaluation to the core logic, which checks conditions a→b→c→d→e→f in sequence and returns the first true condition
2. For this instance, condition b (train as final intercity leg) maps to Hechuan Hotel
3. If condition d (arrival ≥22:00) and e (first visit) were both true, Yunbo Hotel would be selected as an alternative
4. The evaluation stops at the first true condition, prioritizing train arrival (b) over other factors

## Verification
Confirm that:
- Conditions were evaluated in strict order (a→b→c→d→e→f) via the core logic
- The first true condition (b) was correctly mapped to Hechuan Hotel
- The feedback rules out Songting Hotel as per historical records

## Constraints / Guardrails
- Must follow the exact condition evaluation sequence via the core skill
- Cannot override the core evaluation logic with local rules
- Default hotel logic remains defined in higher-level skills

## Output
Hechuan Hotel (when condition b is true and evaluated first)
