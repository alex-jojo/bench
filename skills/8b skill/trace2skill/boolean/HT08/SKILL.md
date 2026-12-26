---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Evaluate conditions a → b → c sequentially**: Check for the first true condition. 
2. **Condition a**: Confirm meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59=true, 09:00=false). 
3. **Condition b**: Verify lead guest’s final intercity leg is a train (high-speed or conventional) = true; false for coach/flight/car. 
4. **Condition c**: Ensure booking covers ≥3 consecutive nights. 
5. **Default**: If all conditions fail, select Songting Hotel. 
6. **Priority**: Always check a → b → c. First true condition determines outcome.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Key Conditions & Evaluation
- **a**: Meeting time < 09:00 (e.g., 08:59=true, 09:00=false). 
- **b**: Train arrival (high-speed/conventional) = true; coach/flight/car = false. 
- **c**: ≥3 consecutive nights. 
- **Default**: Songting Hotel (used if all a-c fail). 

### Success Patterns
- **H14**: 08:30 meeting (a=true) → Songting Hotel. 
- **H19**: 08:30 meeting (a=true) → Hechuan Hotel. 
- **H11**: Train arrival (b=true) → Yunbo Hotel. 

### Condition-to-Hotel Mapping
- a (meeting <09:00) → Songting Hotel
- b (train arrival) → Yunbo Hotel
- c (3+ nights) → Hechuan Hotel
- Default → Songting Hotel

## References
Consult a linked note when its description applies to the trip.
