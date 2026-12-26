---
name: ht-ht01-h06
description: |
  Hotel selection for instance H06 with condition-based priority logic and instance-specific exclusions
---

# Hotel Selection for Instance H06

## Purpose
Selects hotel based on trip conditions using prioritized condition evaluation (a > b > c > d) while applying instance-specific exclusions.

## When to Use
- For trip itineraries with specific condition combinations
- When condition a-f need prioritized evaluation
- When multiple conditions may apply to a trip

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a-f are evaluated | provides: hotel selection based on priority]
2. If condition a is true, set hotel to "Songting Hotel" (overrides Hechuan Hotel exclusion)
3. Else use result from condition-evaluation-priority
4. If condition a is true, ensure hotel is not "Hechuan Hotel"
5. Default to "Qinglan Hotel" if all conditions false

## Verification
- Confirm hotel selection aligns with condition evaluation priority
- Validate exclusion of "Hechuan Hotel" when condition a is true
- Ensure default selection follows shared logic

## Constraints / Guardrails
- Must follow shared priority order (a > b > c > d)
- Cannot override condition mappings in shared skill
- Requires complete condition evaluation before default
- Preserves instance-specific exclusions (e.g., Hechuan Hotel)

## Output
- Hotel name based on first true condition or default
