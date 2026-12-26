# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel selection for a business trip based on company travel policy conditions (a-f) and lead guest details.

## Possible Strategies
Evaluate conditions a-f in order using retrieved skill patterns. Select the first matching hotel from the four options; default to Qinglan Hotel if no conditions match.

## Retrieved Lessons
- HT-ht07-h19: Train arrival (b=true) + late arrival (d=true) + early meeting (a=true) → Hechuan Hotel
- HT-ht07-h11: Late arrival (d=true) + 3+ nights (c=true) + solo travel (f=false) → Qinglan Hotel
- HT-ht07-h10: 3+ nights (c=true) + late arrival (d=true) → Hechuan Hotel
- HT-ht07-h14: Train arrival (b=true) + group travel (f=true) → Hechuan Hotel
- HT-ht07-h05: Early meeting (a=true) → Songting Hotel

## Execution Checklist
1. Parse trip details to determine truth values of facts a-f:
   - a: Meeting starts strictly before 09:00 on morning after check-in date
   - b: Final intercity leg is a train (not bus/car/flight)
   - c: Booking covers at least 3 consecutive nights
   - d: Arrival at or after 22:00 on check-in date
   - e: Lead guest's first visit to destination
   - f: At least 2 people on trip (including lead guest)

2. Evaluate conditions in order:
   - If a is true → Songting Hotel
   - If (b AND f) is true → Hechuan Hotel
   - If (c AND d) is true → Hechuan Hotel
   - If (d AND c AND f=false) is true → Qinglan Hotel
   - If none of the above apply → Qinglan Hotel (default)

3. Special case handling:
   - Car arrival (b=false) + late arrival (d=true) + 2 nights (c=false) + solo travel (f=false) → Qinglan Hotel (default)

## Cautions
- Default Qinglan Hotel selection is fallback when all conditions fail
- Must strictly follow time thresholds (e.g., 09:00 is not "before")
- Travel method classification (train vs car/bus/flight) is critical for condition b
- Condition c (3+ nights) must be explicitly evaluated
- Solo travel (f=false) may trigger different logic in some conditions

Current observations and environment feedback always override this skill.