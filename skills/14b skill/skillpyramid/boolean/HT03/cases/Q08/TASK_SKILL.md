# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on the company's travel policy using conditions a-f.

## Possible Strategies
Evaluate conditions a-f in sequence to identify the first true condition. Map to the corresponding hotel using retrieved rules. If no conditions apply, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- HT-ht03-h10: Maps e (first visit) and d (late-night arrival) to Songting Hotel
- HT-ht03-h12: Selects Hechuan Hotel for c (three nights) AND d (arrival ≥22:00)
- HT-ht03-h20: Selects Yunbo Hotel when b (train travel) is the first true condition

## Execution Checklist
1. Parse itinerary for key facts:
   - Arrival time: 19:30 on check-in date (d = false)
   - Meeting time: 09:30 next day (a = false)
   - Travel mode: Flight (b = false)
   - Stay duration: 1 night (c = false)
   - First visit: Yes (e = true)
   - Group size: 1 person (f = false)

2. Evaluate conditions in order a → b → c → d → e → f:
   - a = false (meeting at 09:30)
   - b = false (flight, not train)
   - c = false (1 night)
   - d = false (arrival at 19:30)
   - e = true (first visit)
   - f = false (only lead guest)

3. Map the first true condition (e = true) to a hotel:
   - No explicit rule maps e alone to a hotel
   - Default hotel (Qinglan Hotel) applies when no conditions are met

## Cautions
- Conditions must be evaluated in strict order a-f
- Arrival time must be interpreted in local destination time
- Default hotel (Qinglan) is assumed when no conditions apply
- Inter-city travel mode (flight vs. train) affects condition b

Current observations and environment feedback always override this skill.