# Hotel Selection Based on Train Arrival and Stay

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the lead guest's travel conditions, including train arrival, stay duration, and first-time visit.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check the conditions a, b, c, d, e, f in sequence. The first true condition dictates the hotel selection.
2. **Condition b (Train Arrival)**: If the lead guest arrives via train, select Yunbo Hotel.
3. **Condition c (Three-Night Stay)**: If the stay is for three consecutive nights, select Hechuan Hotel unless train arrival applies.
4. **Default**: If no conditions are met, use the default hotel selection.

## Retrieved Lessons
- **hotel-selection-train-arrival**: Select Yunbo Hotel when the lead guest's final intercity leg is a train.
- **HT-ht01-h20**: Select Hechuan Hotel for three consecutive nights unless train arrival applies, in which case Yunbo is selected.
- **HT-ht01-h11**: Select Yunbo Hotel when train arrival is true.

## Execution Checklist
1. **Check Condition b**: 
   - Lead guest arrives via train (high-speed train). 
   - If true, select **Yunbo Hotel**.
2. **Check Condition c**: 
   - Stay is for three consecutive nights. 
   - If true, select **Hechuan Hotel** unless train arrival applies (use Yunbo instead).
3. **Check Condition a**: 
   - Meeting starts strictly before 09:00 on the morning after check-in. 
   - If true, use this condition's criteria (not specified in retrieved skills).
4. **Check Condition d**: 
   - Arrival at or after 22:00 on the check-in date. 
   - If true, use this condition's criteria (not specified in retrieved skills).
5. **Check Condition e**: 
   - First-time visit to the destination city. 
   - If true, use this condition's criteria (not specified in retrieved skills).
6. **Check Condition f**: 
   - At least two people on the trip. 
   - If true, use this condition's criteria (not specified in retrieved skills).
7. **Default**: 
   - If none of the above conditions apply, select the default hotel (not specified in retrieved skills).

## Cautions
- **Condition a**: No specific hotel is defined in retrieved skills, so prioritize train arrival or stay duration if a is true.
- **Condition e (First Visit)**: Not part of the three conditions but may influence the default selection.
- **Condition f (Multiple Guests)**: Not applicable here as only the lead guest is traveling.
- **Ambiguity in Conditions**: If multiple conditions are true, prioritize the first one in the evaluation sequence.