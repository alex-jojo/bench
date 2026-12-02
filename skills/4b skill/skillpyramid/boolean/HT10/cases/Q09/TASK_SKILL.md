# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, considering conditions related to arrival time, transportation method, and trip duration.

## Possible Strategies
Evaluate the three conditions in order. If none are met, apply the default based on the remaining facts (arrival time, first visit, and trip size). The default is determined by the first valid condition or the remaining facts.

## Retrieved Lessons
- HT-ht10-h19: Default criteria include arrival time, first visit, and trip size.
- HT-ht10-h09: Meeting time before 09:00 selects Yunbo Hotel.
- HT-ht10-h03: Train arrival selects Yunbo Hotel.
- HT-ht10-h13: Default is Yunbo Hotel when d (arrival after 22:00) is true and e (first visit) is true.
- HT-ht10-h02: Meeting time before 09:00 selects Songting Hotel.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting at 09:30 → **False**.
2. **Check Condition b**: Final intercity leg is by train.  
   - Arrival by flight → **False**.
3. **Check Condition c**: Booking covers at least three nights.  
   - One-night stay → **False**.
4. **Check Condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival at 19:30 → **False**.
5. **Check Condition e**: First visit to the city.  
   - True.
6. **Check Condition f**: At least two people on the trip.  
   - Only lead guest → **False**.

Since all three conditions (a, b, c) are false, apply the default based on remaining facts (d, e, f).  
- **d** is false (arrival at 19:30), **e** is true (first visit), **f** is false (single traveler).  
- Default is determined by **e** (first visit) and **f** (single traveler).  
- Based on retrieved lessons, **Yunbo Hotel** is selected for first-time visits.

## Cautions
- Ensure conditions are evaluated in order.  
- Verify that all facts are applied correctly.  
- The default may depend on first visit and arrival time.  
- If the default is ambiguous, prioritize the first valid condition or remaining facts.  
Current observations and environment feedback always override this skill.