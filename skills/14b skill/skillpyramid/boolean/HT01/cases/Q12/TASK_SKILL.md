# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip by evaluating conditions a-f in sequence and applying the first true condition or a default if all are false.

## Possible Strategies
Evaluate conditions in strict order (a → f). For each condition:
1. Check if it is true based on trip data
2. If true, select the hotel associated with that condition
3. Stop evaluation after the first true condition
4. If all conditions are false, apply the predefined default hotel selection

## Retrieved Lessons
- hotel-selection-protocol: Evaluates conditions a-f in sequence to select a hotel
- HT-abstract-hotel-selection: Abstract protocol for hotel selection based on conditions
- HT-ht01-h07: Provisional skill for instance H07 with similar parameters

## Execution Checklist
1. Parse trip details:
   - Arrival time: 20:40 (d = false)
   - Meeting time: 14:00 (a = false)
   - Travel method: high-speed train (b = true)
   - First visit: yes (e = true)
   - Travelers: 3 (f = true)
   - Nights booked: 1 (c = false)

2. Evaluate conditions in order:
   - Condition 1: a AND e → false (a is false)
   - Condition 2: b AND d → false (d is false)
   - Condition 3: c AND f → false (c is false)

3. Apply default hotel selection:
   - All conditions are false, so use the default hotel

## Cautions
- Conditions must be evaluated in strict order, stopping at the first true condition
- Arrival time comparison must use local time at destination
- Train travel (including high-speed) is prioritized over other transport types
- Default hotel mapping requires explicit definition not provided in this context

Current observations and environment feedback always override this skill.