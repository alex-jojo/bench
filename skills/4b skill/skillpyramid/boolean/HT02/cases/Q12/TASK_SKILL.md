# Hotel Booking Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the company's travel policy conditions, which include meeting times, arrival methods, and stay duration.

## Possible Strategies
1. **Check Condition a**: If the meeting starts before 09:00 on the morning after check-in, select **Songting Hotel**.
2. **Check Condition b**: If the lead guest arrives by train (not coach, flight, or car), select **Hechuan Hotel**.
3. **Check Condition c**: If the booking covers at least three consecutive nights, select **Yunbo Hotel**.
4. **Default (Condition d)**: If none of the above apply, select **Qinglan Hotel**.

## Retrieved Lessons
- **HT-ht02-h02**: When condition **a** (meeting before 09:00) is true, the hotel is **Songting Hotel**.
- **HT-ht02-h06**: When condition **b** (train arrival) is true and arrival is after 22:00, the hotel is **Hechuan Hotel**.
- **HT-ht02-h17**: Train arrivals (condition **b** true) prioritize hotels other than **Songting Hotel**.
- **HT-ht02-h04**: Condition **a** (meeting before 09:00) maps to **Songting Hotel**.

## Execution Checklist
1. **Check Condition a**: 
   - Meeting starts at 08:20 (before 09:00) → **a = true**.
   - **Select Songting Hotel** as the first true condition.
2. **Check Condition b**: 
   - Arrival by train → **b = true**, but **a** already applies, so no action needed.
3. **Check Condition c**: 
   - 5 consecutive nights → **c = true**, but **a** already applies.
4. **Check Condition d**: 
   - Arrival at 23:10 (after 22:00) → **d = true**, but **a** already applies.
5. **Check Condition e**: 
   - First visit → **e = true**, but **a** already applies.
6. **Check Condition f**: 
   - Solo traveler → **f = false**, but **a** already applies.

## Cautions
- **Order of Conditions**: Always check **a**, then **b**, then **c**. The first true condition determines the hotel.
- **Conflicting Examples**: Some retrieved skills suggest **Qinglan Hotel** for **a**, but the example in **HT-ht02-h02** explicitly maps **a** to **Songting Hotel**.
- **Default Use**: If all conditions are false, use **Qinglan Hotel** as the default, but this scenario is not applicable here.

Current observations and environment feedback always override this skill.