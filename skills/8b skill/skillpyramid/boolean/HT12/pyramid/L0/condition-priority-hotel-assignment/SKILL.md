---
name: condition-priority-hotel-assignment
description: |
  Determines hotel selection based on priority conditions (a → b → c) and default fallback (Qinglan Hotel)
---

## Purpose
Selects the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## When to Use
When selecting a hotel for a business trip with defined conditions (a-f) and a need for priority-based decision-making.

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Travel method (b)
- Stay duration (c)
- Arrival time (d)
- First visit status (e)
- Group size (f)

## Workflow
1. **Evaluate conditions in strict priority order**: 
   - **Condition a**: Meeting starts strictly before 09:00 on the day after check-in (08:59 is true, 09:00 and 09:10 are false).
   - **Condition b**: Lead guest's intercity leg is a train (true for train, false for coach, flight, or car).
   - **Condition c**: Booking covers at least three consecutive nights.
2. **Select hotel associated with the first true condition**:
   - If **a** is true → Select hotel mapped to **a** (e.g., Songting Hotel in some cases, but feedback rules out others).
   - If **b** is true → Select hotel mapped to **b** (e.g., Songting Hotel in some cases, but feedback rules out others).
   - If **c** is true → Select hotel mapped to **c** (e.g., Songting Hotel in some cases).
3. **If all conditions (a-c) are false**, apply **default selection (Qinglan Hotel)**.
4. **Verify condition evaluation order** matches a → b → c and ensure the hotel selection corresponds to the first true condition.

## Verification
- Confirm condition evaluation order matches a → b → c.
- Validate hotel selection corresponds to the first true condition.
- Ensure default applies only when all conditions (a-c) are false.
- Cross-check feedback to rule out incorrect mappings (e.g., Songting Hotel for condition a in some cases).

## Constraints / Guardrails
- Conditions must be evaluated in fixed priority order (a → b → c).
- No condition overrides earlier conditions in the sequence.
- Default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false.
- Hotel-specific mappings are defined in implementing skills, but conflicting mappings (e.g., a → Songting, Qinglan, or Hechuan) are resolved via priority order and feedback.

## Output
Hotel selection based on priority condition evaluation framework, with the first true condition determining the result or default fallback.
