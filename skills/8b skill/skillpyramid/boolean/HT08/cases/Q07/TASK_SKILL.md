# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (three-night stay) in order. Incorporate first-visit (e) and group size (f) as secondary factors.

## Possible Strategies
1. **Evaluate Conditions a → b → c**: Check if the first meeting is before 09:00 (a), if the lead guest arrives by train (b), or if the booking covers three nights (c). 
2. **Check for First Visit (e)**: If the lead guest is visiting the city for the first time, prioritize Hechuan Hotel regardless of other conditions. 
3. **Group Size (f)**: If the trip includes multiple travelers, ensure the hotel accommodates the group. 

## Retrieved Lessons
- **HT-ht08-h17**: When the lead guest's first visit condition (e = true) is met, override the condition evaluation workflow and select **Hechuan Hotel**. 
- **HT-ht08-h01**: If the lead guest arrives by train (b = true), use the condition evaluation workflow to determine the hotel. 
- **hotel-selection-a**: If a meeting is scheduled before 09:00 (a = true), select **Songting Hotel**, but exclude it if feedback rules it out. 

## Execution Checklist
- **Verify Condition a**: The first meeting is at 14:00, which is after 09:00 → **a = false**. 
- **Confirm Intercity Transport (b)**: The lead guest arrives by high-speed train → **b = true**. 
- **Check Booking Duration (c)**: The trip covers one night → **c = false**. 
- **First Visit (e)**: The lead guest is visiting the city for the first time → **e = true**. 
- **Group Size (f)**: 3 travelers, including the lead guest → **f = true**. 

**Decision**: Since **e = true** (first visit), override the condition evaluation workflow and select **Hechuan Hotel** as per HT-ht08-h17.

## Cautions
- **Condition Precedence**: Conditions a → b → c are evaluated in strict order. If **e = true**, it overrides the workflow regardless of other conditions. 
- **Train Arrival (b)**: Even if **b = true**, **e = true** takes priority. 
- **Group Size (f)**: Ensure the selected hotel accommodates all travelers. 
- **Feedback Rules**: If feedback rules out specific hotels (e.g., Songting Hotel), adjust selections accordingly. 

Current observations and environment feedback always override this skill.