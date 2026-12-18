---
name: HT-ht11-h13
description: |
  Determines hotel selection when condition a is true and arrival time is before 22:00, leveraging shared condition evaluation logic.
---

## Purpose
Identifies hotel selection when condition a is true and arrival time is before 22:00, leveraging shared condition evaluation logic.

## When to Use
When selecting a hotel where condition a is true and arrival time is before 22:00, and the evaluation order of conditions is already established.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Reuse of condition evaluation order from shared skill

## Workflow
[reuse skill: condition-evaluation-order | when: evaluating conditions a → b → c | provides: strict condition priority]  
1. Confirm condition `a` (meeting before 09:00) is true via shared evaluation order  
2. Verify arrival time is before 22:00 (d = false)  
3. Rule out Yunbo Hotel for this scenario  
4. Maintain unresolved mapping to specific hotel options (Qinglan, Songting, Hechuan)  

## Verification
Confirm the hotel selection excludes Yunbo Hotel when condition a is true and arrival time is before 22:00.

## Constraints / Guardrails
- Relies on pre-established condition evaluation order from shared skill  
- Does not resolve hotel mapping for condition a without additional data  
- Default selection only applies when all three conditions are false  

## Output
The hotel selected based on condition a being true and arrival time before 22:00, excluding Yunbo Hotel.
