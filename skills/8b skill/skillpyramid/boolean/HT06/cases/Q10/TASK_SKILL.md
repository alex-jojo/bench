# Hotel Selection for Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for trips arriving via train (condition b = true) using shared condition evaluation logic with train-specific exclusions.

## Possible Strategies
1. Evaluate conditions in strict order (a → b → c → d → e → f)
2. Prioritize train arrival (condition b) as the first true condition
3. Exclude Yunbo Hotel for train arrivals while using shared condition-evaluation logic

## Retrieved Lessons
- When condition b (train arrival) is true, Qinglan Hotel is selected (HT-ht06-h17)
- Train arrivals exclude Yunbo Hotel (hotel-selection-train-arrival)
- Conditions must be evaluated in strict order with first true condition overriding others

## Execution Checklist
- Check if lead guest arrives by train (condition b = true)
- Verify meeting time (condition a) is false (09:10 is after 09:00)
- Confirm arrival time (21:15) is before 22:00 (condition d = false)
- Ensure single traveler (condition f = false)
- Confirm first visit (condition e = true)
- Apply train-specific exclusion of Yunbo Hotel
- Select Qinglan Hotel when condition b is first true

## Cautions
- Assumes train arrival (b=true) and excludes Yunbo Hotel for this scenario
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- The first true condition overrides all subsequent conditions
- Default option only used when all conditions are false

Current observations and environment feedback always override this skill.