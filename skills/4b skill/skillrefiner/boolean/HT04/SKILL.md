---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
- If condition a (meeting starts before 09:00 on the day after check-in) is true, select **Songting Hotel**.
- If condition b (train arrival) is true, select **Yunbo Hotel**.
- If condition c (three consecutive nights) is true, select **Hechuan Hotel**.
- If none of the above conditions are true, select **Songting Hotel** as the default.

## Key Observations
- HT04/H02: Condition b (train arrival) is true, hotel is **Qinglan Hotel** (conflict with rule). 
- HT04/H01: Condition b is true, hotel is **Yunbo Hotel** (confirmed by feedback). 
- HT04/H08: Condition a is true, hotel is **Songting Hotel** (confirmed by feedback). 
- HT04/H18: Condition b and c are true, hotel is **Hechuan Hotel** (confirmed by feedback). 
- HT04/H20: All conditions false, hotel is **Songting Hotel** (confirmed by feedback). 

## Conflicts Resolved
- Condition b (train arrival) maps to **Yunbo Hotel** (HT04/H01) and **Qinglan Hotel** (HT04/H02). Feedback confirms **Yunbo Hotel** as correct for HT04/H01. 
- Condition a (meeting before 09:00) maps to **Songting Hotel** (HT04/H08) and **Hechuan Hotel** (HT04/H06). Feedback confirms **Songting Hotel** for HT04/H08. 
- Condition c (three nights) maps to **Hechuan Hotel** (HT04/H18). 

