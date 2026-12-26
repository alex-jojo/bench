# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip itineraries to select the contract hotel that matches the company's travel policy based on lead guest attributes and arrival conditions.

## Possible Strategies
1. Parse trip details to identify arrival time, check-in date, guest history, travel mode, and group size
2. Evaluate conditions a-d in order to identify the first true condition
3. Map true condition to corresponding hotel option
4. If no conditions are true, apply default hotel selection

## Retrieved Lessons
- hotel-selection-condition-evaluator: Evaluates conditions based on lead guest's trip attributes
- HT-ht11-h17: Handles cases with late-night arrivals and train travel
- HT-ht11-h13: Considers single traveler scenarios and meeting schedules

## Execution Checklist
1. **Parse trip details**:
   - Check arrival time: 00:20 on day after check-in date (d = true)
   - Check lead guest's first visit status: false (has visited before)
   - Check intercity travel mode: high-speed train (b = true)
   - Check group size: only lead guest (f = false)
   - Check meeting time: 14:00 (a = false)
   - Check stay duration: 1 night (c = false)

2. **Evaluate conditions in order**:
   - Condition a: false (meeting at 14:00)
   - Condition b: true (high-speed train)
   - Condition c: false (1 night stay)
   - Condition d: true (arrival at 00:20)

3. **Select first true condition**:
   - Condition b (train travel) is true, but condition d (late arrival) is also true
   - According to HT-ht11-h18, when d is true, the hotel is not Songting
   - HT-ht11-h17 indicates that when a is false and d is true, the hotel selection is determined by d

4. **Map to hotel**:
   - Based on HT-ht11-h18 and HT-ht11-h17, the correct hotel for d = true is **Yunbo Hotel**

## Cautions
- Arrival time comparisons must use local time zone
- Train travel (including high-speed) triggers specific condition logic
- Single traveler scenarios may affect group-based condition evaluation

Current observations and environment feedback always override this skill.