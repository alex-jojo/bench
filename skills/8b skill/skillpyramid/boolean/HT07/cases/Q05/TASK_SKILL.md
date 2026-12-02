# Hotel Selection with Conditional Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on trip itinerary data by evaluating conditions in a strict priority order (a > b > c > d > e > f) and mapping the first true condition to a hotel option or defaulting to Qinglan Hotel.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (train arrival), c (three nights), d (arrival after 22:00), e (first visit), f (party size ≥2).
2. Map the first true condition to its corresponding hotel (Songting for b=true, Hechuan for b=true, Yunbo for c=true, Qinglan for d=true).
3. Default to Qinglan Hotel if all conditions are false.

## Retrieved Lessons
- **condition-evaluation-process**: Conditions must be evaluated in strict order (a > b > c > d > e > f). The first true condition determines the hotel.
- **HT-ht07-h06**: If condition b (train arrival) is true, select **Songting Hotel**.
- **ht-ht07-h14**: If condition b (train arrival) is true, select **Hechuan Hotel**.
- **HT-ht07-h16**: Override logic for conditions c (three nights) and d (arrival after 22:00) to select **Yunbo Hotel** or **Qinglan Hotel**, respectively.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - *Answer*: No (meeting at 14:00).
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - *Answer*: No (flight + metro, so b = false).
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - *Answer*: No (only one night).
4. **Check condition d**: Is arrival at or after 22:00 on the check-in date?  
   - *Answer*: No (arrival at 20:40).
5. **Check condition e**: Is this the lead guest's first visit?  
   - *Answer*: No (visited before).
6. **Check condition f**: Are there at least two people on the trip?  
   - *Answer*: Yes (3 travelers).

7. **Map first true condition (f)**: No explicit hotel mapping for f in retrieved skills.  
   - **Default to Qinglan Hotel** (per condition-evaluation-process).

## Cautions
- Ensure conditions are evaluated in strict priority order (a > b > c > d > e > f).
- Flight arrivals (b=false) require default logic unless overridden.
- Verify all six facts are uniquely applied across conditions.
- No explicit mapping for condition f (party size ≥2); default to Qinglan Hotel.
Current observations and environment feedback always override this skill.