# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on pre-defined conditions and the lead guest's itinerary.

## Possible Strategies
Evaluate three ordered conditions (a → b → c) using the six facts (a-f). The first true condition determines the hotel selection. If all conditions fail, apply the default hotel.

## Retrieved Lessons
- HT-ht04-h19: High-speed train arrival (b) and early meeting time (a) with first visit (e) map to Hechuan Hotel.
- HT-ht04-h06: Early meeting time (a) alone maps to Hechuan Hotel.
- ht-ht04-abstract-condition-eval: Conditions must be evaluated in strict priority order (a → b → c) with hotel mappings defined per instance.

## Execution Checklist
1. Parse the trip itinerary to identify values for conditions a-f:
   - a: Meeting starts before 09:00 on the morning after check-in (True in this case: 08:30).
   - b: Final intercity leg is a train (True: high-speed train).
   - c: At least 3 consecutive nights (True: 3 nights).
   - d: Arrival at or after 22:00 on check-in date (False: 19:30).
   - e: First visit to the city (True).
   - f: At least two people on the trip (False: only lead guest).

2. Evaluate conditions in strict order:
   - **Condition 1 (a AND e):** Meeting before 09:00 AND first visit. Both are true → **Hechuan Hotel** is selected immediately.

3. **No further conditions or default needed** since Condition 1 is true.

## Cautions
- Ensure conditions are evaluated in the exact sequence a → b → c.
- Default hotel (Songting) is only used if all three conditions fail.
- Do not assume hotel mappings without explicit instance rules.
- Conflicting conditions (e.g., a and b both true) must follow the ordered evaluation rule.

Current observations and environment feedback always override this skill.