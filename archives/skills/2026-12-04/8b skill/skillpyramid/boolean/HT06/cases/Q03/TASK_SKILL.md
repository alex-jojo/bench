# Hotel Selection for Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for trips arriving via train (condition b = true) using shared condition evaluation logic with train-specific exclusions.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f
2. Check if the lead guest's intercity leg is a train (condition b)
3. Confirm arrival time (23:10) and meeting time (09:10) against conditions d and a
4. Select hotel based on the first true condition, excluding Yunbo Hotel for train arrivals

## Retrieved Lessons
- When condition b (train arrival) is true and evaluates first, Qinglan Hotel is selected (HT-ht06-h10, HT-ht06-h17)
- Yunbo Hotel is explicitly excluded for train arrivals (hotel-selection-train-arrival)
- Condition order is critical (a → b → c → d → e → f) and must be strictly followed

## Execution Checklist
- Verify the lead guest's intercity leg is a train (condition b = true)
- Confirm arrival time (23:10) meets condition d (true)
- Check meeting time (09:10) against condition a (false)
- Ensure no other conditions (c, e, f) override condition b
- Select Qinglan Hotel when condition b is the first true condition

## Cautions
- Condition b takes priority over other conditions when true
- Arrival time (23:10) affects condition d but is evaluated after condition b
- Yunbo Hotel is excluded for train arrivals (condition b = true)
- Always follow the strict condition evaluation order (a → b → c → d → e → f)

Current observations and environment feedback always override this skill.