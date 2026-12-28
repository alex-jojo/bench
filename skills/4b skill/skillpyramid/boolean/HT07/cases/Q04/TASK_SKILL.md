# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's intercity travel mode and meeting time, prioritizing condition b (train arrival) when applicable.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). If true, select Songting Hotel as per the train arrival rule.
2. If condition b is false, evaluate conditions a, c, d, e, f in order. Use the first true condition's hotel.
3. If all conditions are false, default to "Qinglan Hotel".

## Retrieved Lessons
- HT-ht07-h06: Train arrival (condition b) → Songting Hotel.
- HT-ht07-h11: Train arrival and meeting time → Songting Hotel.
- HT-ht07-h13: Meeting time < 09:00 → Songting Hotel (but not applicable here).

## Execution Checklist
1. **Check condition b**: Final intercity leg is a high-speed train (true in this case).
2. **Confirm condition b is true**: If yes, select "Songting Hotel".
3. **If condition b is false**: 
   - Check condition a: Meeting starts at 09:30 (after 09:00 → false).
   - Check condition c: One-night stay (false).
   - Check condition d: Arrival at 19:30 (before 22:00 → false).
   - Check condition e: Lead guest has visited before (false).
   - Check condition f: Only one person (false).
4. **Default**: If all conditions are false, select "Qinglan Hotel".

## Cautions
- Ensure conditions are evaluated in order (b → a → c → d → e → f).
- Verify arrival time (19:30) and meeting time (09:30) against cutoffs.
- Confirm stay duration (one night) meets criteria.
- Current observations and environment feedback always override this skill.