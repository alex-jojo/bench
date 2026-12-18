---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
# Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Rules
1. **Condition a (meeting before 09:00):** If true, select **Songting Hotel**. This overrides other conditions.
2. **Condition b (train arrival):** If true and condition a is false, select **Qinglan Hotel**. If condition a is true, this is ignored.
3. **Condition c (three consecutive nights):** If true and conditions a and b are false, select **Yunbo Hotel**.
4. **Condition d (arrival after 22:00):** If true and conditions a, b, and c are false, select **Hechuan Hotel**.
5. **Default:** If all conditions a–d are false, select **Songting Hotel**.

## Company Evidence
- **Condition a** prioritizes Songting Hotel (HT09/H11, HT09/H02, HT09/H05). 
- **Condition b** maps to Qinglan Hotel when a is false (HT09/H01) but conflicts with HT09/H12 (incorrect label). 
- **Condition c** and **d** map to Yunbo and Hechuan, respectively (HT09/H17, HT09/H18, HT09/H20). 
- **Condition e** and **f** are not part of the evaluated conditions.

## References
- HT09/H11: Condition a overrides b and d, selecting Songting Hotel.
- HT09/H18: Condition c selects Hechuan Hotel.
- HT09/H06: Condition a is true but label was incorrect, indicating exceptions when d is also true.

