# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating six key conditions in a specific order.

## Possible Strategies
1. **Condition a**: Check if the meeting starts before 09:00 on the morning after check-in. If true, select the hotel associated with this condition.
2. **Condition b**: If the lead guest arrives by train (high-speed or conventional), select the hotel linked to this condition.
3. **Condition c**: If the booking covers at least three consecutive nights, select the hotel associated with this condition.
4. **Condition d**: If the hotel arrival is at or after 22:00 on the check-in date, select the hotel linked to this condition.
5. **Condition e**: If this is the lead guest's first visit to the destination, select the hotel associated with this condition.
6. **Condition f**: If there are at least two people on the trip, select the hotel linked to this condition.
7. **Default**: If none of the above conditions apply, use the default hotel.

## Retrieved Lessons
- **Condition b (train arrival)**: When the lead guest arrives by train (high-speed or conventional), the hotel is **Songting Hotel** (HT-ht10-h20).
- **Condition c (three-night stay)**: If the booking covers three consecutive nights, the hotel is **Qinglan Hotel** (HT-ht10-h07).
- **Condition d (arrival after 22:00)**: If the arrival is at or after 22:00, the hotel is **not Hechuan Hotel** (HT-ht10-h15).
- **Condition a (meeting before 09:00)**: If the meeting starts before 09:00, the hotel is **Yunbo Hotel** (HT-ht10-h18).

## Execution Checklist
1. **Check Condition a**: Is the meeting scheduled strictly before 09:00 on the morning after check-in?  
   - If true, select **Yunbo Hotel**.
   - If false, proceed to Condition b.

2. **Check Condition b**: Is the lead guest traveling by train (high-speed or conventional)?  
   - If true, select **Songting Hotel**.
   - If false, proceed to Condition c.

3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - If true, select **Qinglan Hotel**.
   - If false, proceed to Condition d.

4. **Check Condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - If true, select a hotel other than **Hechuan Hotel**.
   - If false, proceed to Condition e.

5. **Check Condition e**: Is this the lead guest's first visit to the destination?  
   - If true, select the hotel associated with this condition.
   - If false, proceed to Condition f.

6. **Check Condition f**: Are there at least two people on the trip?  
   - If true, select the hotel associated with this condition.
   - If false, use the default hotel.

## Cautions
- Ensure conditions are evaluated in strict order. Conflicting examples require careful alignment with the task's specific facts.
- If the arrival time meets **Condition d** (22:00 or later), **Hechuan Hotel** is excluded, but the exact hotel selection depends on other conditions.
- When **Condition b** (train arrival) is true, **Songting Hotel** is the default, unless other conditions override it.
- If **Condition a** is true (meeting before 09:00), **Yunbo Hotel** is selected, even if other conditions apply.
- The default hotel (**Qinglan Hotel**) is used only if none of the conditions apply.