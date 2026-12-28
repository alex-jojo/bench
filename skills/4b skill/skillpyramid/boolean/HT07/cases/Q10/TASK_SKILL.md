# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions and itinerary details, following the priority order of conditions a, b, c, d, e, f.

## Possible Strategies
1. Check condition a (meeting time < 09:00 on day after check-in). If true, select Songting Hotel.
2. If condition a is false, evaluate conditions b (train arrival), c (three-night stay), d (arrival after 22:00), e (first visit), and f (group size) in order.
3. Use the first true condition's hotel selection or default to Qinglan Hotel if none are true.

## Retrieved Lessons
- HT-ht07-h13: When condition a is true, select Songting Hotel.
- HT-ht07-h06: Train arrival (condition b) overrides other conditions but is false here.
- HT-ht07-h11: Condition a takes priority over other conditions.

## Execution Checklist
- Check if meeting time (08:59) is strictly before 09:00 → **True** (condition a is true).
- Confirm arrival mode is coach (condition b is false).
- Verify three-night stay (condition c is true but overridden by a).
- Validate arrival time (21:59) is before 22:00 → **False** (condition d is false).
- Confirm first visit (condition e is false).
- Check group size (condition f is false).

## Cautions
- Condition a takes priority over other conditions. Even if condition c (three nights) is true, condition a overrides it.
- Arrival by coach (not train) makes condition b false.
- The default hotel (Qinglan) is only used if all conditions are false.
- Always verify meeting time is strictly before 09:00 for condition a.