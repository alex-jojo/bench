---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
# Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Rules
1. **Condition c (three consecutive nights)**: If true, select **Hechuan Hotel**. (Supported by HT06/H07, HT06/H14)
2. **Condition e (first visit)**: If true, select **Qinglan Hotel**. (Supported by HT06/H15)
3. **Condition b (train intercity leg)**: If true, select **Yunbo Hotel**. (Supported by HT06/H11, HT06/H10)
4. **Condition a (meeting before 09:00)**: If true, select **Hechuan Hotel**. (Supported by HT06/H01, HT06/H08)
5. **Default**: If all conditions are false, select **Songting Hotel**.

## Notes
- Condition **e** overrides **b** when both are true. (HT06/H15)
- Condition **c** takes precedence over **a** when both are true. (HT06/H02)
- Condition **b** may map to **Yunbo** or **Qinglan** depending on additional factors (e.g., arrival time). (HT06/H10, HT06/H11)

