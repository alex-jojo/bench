# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on ordered condition evaluation of trip facts (a-f).

## Possible Strategies
Evaluate three ordered conditions derived from trip facts (a-f) in sequence, using the first true condition to select a hotel. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **ht-ht04-abstract-condition-eval**: Ordered condition evaluation pattern for hotel selection
- **HT-ht04-h15**: Arrival time and transportation mode analysis
- **HT-ht04-h19**: Meeting time and check-in date relationships

## Execution Checklist
1. Parse trip facts into condition variables (a-f):
   - a = Meeting starts strictly before 09:00 on the morning after check-in (false, meeting at 14:00)
   - b = Final intercity leg is a train (true, high-speed train)
   - c = Booking covers at least three consecutive nights (false, one-night stay)
   - d = Arrival at or after 22:00 on check-in date (true, arrival at 00:20 next day)
   - e = First visit to the city (false, prior visit)
   - f = At least two travelers (false, only lead guest)

2. Evaluate conditions in strict priority order:
   - **Condition a**: false (meeting at 14:00)
   - **Condition b**: true (train arrival) combined with d (arrival after 22:00)
   - **Condition c**: false (only one night)

3. Select hotel based on first true condition:
   - Condition b (train arrival with late-night check-in) maps to **Hechuan Hotel** (based on HT-ht04-h13 default and HT-ht04-h19 pattern)

## Cautions
- Must ensure each of the six facts (a-f) is used exactly once across the three conditions
- Arrival time comparisons must use local time as specified
- Train vs. non-train transportation distinction is critical for condition b
- Default hotel selection must be clearly defined when all conditions fail

Current observations and environment feedback always override this skill.