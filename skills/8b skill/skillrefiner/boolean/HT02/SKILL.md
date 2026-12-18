---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
# Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Conditions
1. **Condition a (meeting before 09:00)**: If true, select **Qinglan Hotel**.
2. **Condition b (train arrival)**: If true, select **Hechuan Hotel**.
3. **Condition c (three consecutive nights)**: If true, select **Yunbo Hotel**.

## Default
If all conditions are false, select **Songting Hotel**.

## References
- Condition a (meeting before 09:00) prioritizes Qinglan Hotel (HT02/H01, HT02/H19). 
- Condition b (train arrival) prioritizes Hechuan Hotel (HT02/H10, HT02/H14, HT02/H17). 
- Condition c (three consecutive nights) selects Yunbo Hotel (HT02/H03, HT02/H06). 
- Default (no conditions met) selects Songting Hotel (HT02/H15).