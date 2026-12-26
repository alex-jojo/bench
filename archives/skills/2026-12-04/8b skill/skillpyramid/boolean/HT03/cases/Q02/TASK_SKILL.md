# hotel-selection-condition-evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and the trip itinerary.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in order.
2. If all three conditions are false, use the default option determined by the lead guest's first visit (e) and party size (f).

## Retrieved Lessons
- **HT-ht03-h10**: Songting Hotel is selected when e = true and b = true.
- **condition-a-hechuan-hotel**: Hechuan Hotel is selected when a = true.
- **HT-ht03-h11**: Yunbo Hotel is selected when d = true.
- **HT-ht03-h15**: Songting Hotel is selected when a = true.
- **condition-b-yunbo-hotel**: Yunbo Hotel is selected when b = true.

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - **Result**: False (meeting at 14:00).
2. **Check Condition b**: Lead guest's final intercity leg is a train.  
   - **Result**: False (flight into the city).
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - **Result**: False (one-night stay).
4. **Default Selection**: All conditions (a, b, c) are false.  
   - **Lead Guest's First Visit (e)**: True.  
   - **Party Size (f)**: True (3 travelers).  
   - **Default Hotel**: Qinglan Hotel (based on fallback logic for unmet conditions).

## Cautions
- Flight arrivals (b = false) invalidate train-specific conditions.
- Single-night stays (c = false) affect consecutive night requirements.
- Default selection requires explicit confirmation of all condition failures.