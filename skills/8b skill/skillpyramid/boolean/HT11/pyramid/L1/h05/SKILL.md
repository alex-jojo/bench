---
name: ht-ht11-h05
description: |
  Selects hotel based on condition a when meeting starts before 09:00
---

# Hotel Selection for Early Morning Meetings

## Purpose
Chooses the appropriate hotel when a meeting starts strictly before 09:00 on the day after check-in.

## When to Use
When the trip itinerary includes a meeting that begins at 08:59 or earlier (condition a is true).

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting time
- Hotel options available within budget
- Lead guest's intercity travel details (flight, train, etc.)

## Workflow
[reuse skill: condition-evaluation-order | when: condition a is true | provides: prioritized condition checking]  
1. Verify condition `a` (meeting before 09:00) is true  
2. Select "Songting Hotel" as the default for condition a  
3. Override default if conflicting conditions are detected  

## Verification
Check that "Songting Hotel" is selected when a meeting starts at 08:59 or earlier and no higher-priority conditions apply.

## Constraints / Guardrails
- Only valid when condition `a` is explicitly true
- Must follow the strict evaluation order from condition-evaluation-order
- Cannot override condition priorities

## Output
"Songting Hotel" when condition a is met and no higher-priority conditions apply
