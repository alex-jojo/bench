# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for a business trip itinerary based on standardized condition evaluation and predefined mappings, with special handling for late arrivals and first-time visitors.

## Possible Strategies
Evaluate conditions a-f in sequence (a→b→c→d→e→f), applying the first true condition's hotel mapping. If d and e are both true, exclude Qinglan Hotel and use the default.

## Retrieved Lessons
- HT-ht12-h14: Exclude Qinglan Hotel when arrival is ≥22:00 on check-in date (d = true) and first visit (e = true)
- standardized-condition-evaluation: Evaluate conditions in strict order a→b→c→d→e→f
- HT-ht12-h05: Default hotel selection when all conditions are false

## Execution Checklist
1. Parse trip details for arrival time (23:10), visit status (first time), meeting time (09:10), and nights booked (2)
2. Evaluate conditions in sequence:
   - a: Meeting starts before 09:00? False (09:10)
   - b: Final intercity leg is train? False (arrived by car)
   - c: At least three consecutive nights? False (2 nights)
   - d: Arrival ≥22:00 on check-in date? True (23:10)
   - e: First visit? True
   - f: Group travel? False (solo)
3. Since d and e are both true, apply the exclusion rule from HT-ht12-h14 to exclude Qinglan Hotel
4. Use the default hotel label (Yunbo Hotel) as fallback when d and e are true

## Cautions
- Arrival time must be interpreted in local destination time
- Meeting time must be checked against 09:00 cutoff strictly
- Default hotel selection requires explicit mapping from retrieved skills
- Ensure condition evaluation strictly follows a→b→c→d→e→f order

Current observations and environment feedback always override this skill.