# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions (a, b, c) and the trip itinerary. If no conditions are met, use the default hotel.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a, b, and c sequentially. The first true condition determines the hotel.
2. **Condition a (Meeting Before 09:00)**: If the first meeting after check-in starts strictly before 09:00 (e.g., 08:30), select **Yunbo Hotel**.
3. **Condition b (Train Arrival)**: If the lead guest arrives via train (e.g., high-speed train), select **Qinglan Hotel**.
4. **Condition c (Three Nights Stay)**: If the booking covers at least three consecutive nights, select **Hechuan Hotel**.
5. **Default**: If none of the conditions apply, select **Songting Hotel**.

## Retrieved Lessons
- **Condition a (Meeting Before 09:00)**: When a meeting starts strictly before 09:00, **Yunbo Hotel** is selected (HT-ht01-h07).
- **Condition b (Train Arrival)**: When the lead guest arrives via train, **Qinglan Hotel** is selected (hotel-selection-train-arrival, HT-ht01-h09).
- **Condition c (Three Nights Stay)**: If the stay covers three nights, **Hechuan Hotel** is selected (HT-ht01-h11).
- **Default**: If all conditions are false, **Songting Hotel** is the default (framework).

## Execution Checklist
1. **Check Condition a**: Is the first meeting strictly before 09:00?  
   - **Yes**: Select **Yunbo Hotel**.  
   - **No**: Proceed to Condition b.
2. **Check Condition b**: Does the lead guest arrive via train (high-speed or conventional passenger train)?  
   - **Yes**: Select **Qinglan Hotel**.  
   - **No**: Proceed to Condition c.
3. **Check Condition c**: Is the stay at least three consecutive nights?  
   - **Yes**: Select **Hechuan Hotel**.  
   - **No**: Proceed to Default.
4. **Default**: If all conditions are false, select **Songting Hotel**.

## Cautions
- **Condition Priority**: Always evaluate conditions in the order a > b > c. A true condition overrides lower-priority ones.
- **Train Arrival (b)**: Only applies if the intercity leg is a train (not bus, flight, or car).
- **Arrival Time (d)**: If arrival is before 22:00 on the check-in date, it does not affect the selection unless condition d is explicitly part of the evaluation.
- **First Visit (e)**: While the lead guest is visiting for the first time, this fact is not directly tied to a hotel selection unless part of a condition.
- **Group Size (f)**: At least two people are on the trip, but this does not directly affect the hotel selection unless part of a condition.

Current observations and environment feedback always override this skill.