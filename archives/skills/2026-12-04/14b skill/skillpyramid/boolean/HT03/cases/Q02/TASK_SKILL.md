# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) by evaluating conditions a-f in strict order and applying the first true condition, or using the default if all conditions are false.

## Possible Strategies
1. Parse the trip itinerary to extract check-in date/time, arrival time, meeting schedule, travel mode, visit status, and group size.
2. Evaluate conditions in the strict order: a → b → c → d → e → f.
3. Map the first true condition to its associated hotel, or use the default if no conditions are met.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Confirms evaluation order (a → b → c → d → e → f) and fallback logic.
- **hotel-selection-ordered-condition-evaluation**: Emphasizes sequential evaluation of conditions.
- **hotel-selection-condition-order**: Confirms evaluation sequence and default fallback rules.

## Execution Checklist
1. **Parse Trip Details**:
   - Check-in date/time: 20:40 on check-in date.
   - Meeting after check-in: 14:00 (after 09:00 → **a = false**).
   - Travel mode: Flight → **b = false** (only trains trigger b).
   - Stay duration: 1 night → **c = false** (requires ≥3 nights).
   - Arrival time: 20:40 < 22:00 → **d = false**.
   - First visit: **e = true**.
   - Group size: 3 travelers → **f = true**.

2. **Evaluate Conditions in Order**:
   - **a = false** (meeting at 14:00).
   - **b = false** (flight, not train).
   - **c = false** (1 night < 3).
   - **d = false** (arrival at 20:40 < 22:00).
   - **e = true** (first visit to the city).

3. **Select Hotel**:
   - The first true condition is **e**. Based on retrieved lessons (e.g., HT-ht03-h03), **e = true** maps to **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in the strict order a → b → c → d → e → f.
- Verify that **e** is correctly mapped to a hotel (e.g., Qinglan Hotel) based on historical data.
- Default hotel should only be used if all conditions (a-f) are false.
- If **e** is true but the selected hotel is incorrect, re-evaluate mappings from conditions to hotels.

Current observations and environment feedback always override this skill.