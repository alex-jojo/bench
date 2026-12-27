# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy and specific itinerary conditions.

## Possible Strategies
Evaluate the six conditions in order: a (meeting timing), b (transport type), c (nights), d (arrival time), e (first visit), f (number of travelers). The first true condition dictates the hotel selection. If none apply, use the default option.

## Retrieved Lessons
- **HT-ht04-h03**: Use when the lead guest's final intercity leg is a train (condition b is true).
- **HT-ht04-h07**: Use when the meeting starts before 09:00 on the day after check-in (condition a is true).
- **HT-ht04-h18**: Use when the lead guest's final intercity leg is a train (condition b is true).
- **HT-ht04-h16**: Use when condition a is true (meeting before 09:00) to select Songting Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - The meeting starts at 08:59 → **True**.  
   - Use the shared condition evaluation logic (condition-evaluation-hotel-selection) to determine the hotel.  

2. **Check condition b**: Final intercity leg is a train.  
   - The lead guest arrives by a conventional train → **True**.  
   - However, since condition a is already true, this is evaluated after a.  

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The booking is for 3 nights → **True**.  
   - This is evaluated after a and b.  

4. **Check condition d**: Hotel arrival is at or after 22:00 on check-in date.  
   - Arrival is at 21:59 → **False**.  

5. **Check condition e**: First visit to the destination city.  
   - The lead guest has visited before → **False**.  

6. **Check condition f**: At least two travelers.  
   - Two travelers → **True**.  

**First true condition**: a (meeting before 09:00).  
**Hotel selection**: Based on condition a, delegate to the shared evaluation logic.  

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).  
- Verify that the arrival time (21:59) and meeting time (08:59) align with the local destination's time zone.  
- Confirm the number of travelers and whether this is the lead guest's first visit.  
- If all conditions are false, default to the fourth option (Qinglan Hotel).  

Current observations and environment feedback always override this skill.