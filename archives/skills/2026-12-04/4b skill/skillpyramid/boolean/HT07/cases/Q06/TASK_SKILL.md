# Hotel Selection Based on Travel Policy Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions, considering arrival time, transportation mode, and trip duration.

## Possible Strategies
Evaluate the six conditions (a, b, c, d, e, f) in order. The first true condition determines the hotel. If none are true, use the default. Key conditions include:
- **a**: Meeting before 09:00 on the day after check-in.
- **b**: Final intercity leg is a train (high-speed or conventional).
- **c**: Booking covers at least three nights.
- **d**: Arrival at or after 22:00 on check-in date.
- **e**: First visit to the city.
- **f**: At least two guests.

## Retrieved Lessons
- **HT-ht07-h14**: If the final intercity leg is a train (b = true) and arrival is after 22:00 (d = true), select **Hechuan Hotel**.
- **HT-ht07-h15**: If arrival is after 22:00 (d = true), select **Yunbo Hotel**.
- **HT-ht07-h13**: If meeting is before 09:00 (a = true), select **Songting Hotel**.
- **HT-ht07-h17**: If meeting is before 09:00 (a = true), select **Hechuan Hotel**.
- **HT-ht07-h02**: If meeting is before 09:00 (a = true), select **Songting Hotel**.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting at 14:00 → **False**.
2. **Check condition b**: Final intercity leg is a train.  
   - High-speed train → **True**.
3. **Check condition c**: Booking covers at least three nights.  
   - One-night stay → **False**.
4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival at 00:20 → **True**.
5. **Check condition e**: First visit to the city.  
   - Lead guest has visited before → **False**.
6. **Check condition f**: At least two guests.  
   - Only lead guest → **False**.

Since **condition b** is the first true condition, the hotel is selected based on **b**. However, **condition d** is also true, and **HT-ht07-h14** confirms that when **b** and **d** are both true, the hotel is **Hechuan Hotel**.

## Cautions
- Conditions are evaluated in strict order. Prioritize **b** (train arrival) if true.
- If **d** is true, ensure it aligns with the selected condition (e.g., **b** and **d** together determine **Hechuan Hotel**).
- Always verify the arrival time and transportation mode against the cutoffs.
Current observations and environment feedback always override this skill.