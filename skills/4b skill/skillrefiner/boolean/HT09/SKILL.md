---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
- **Condition a (meeting time):** If the meeting starts before 09:00 on the morning after check-in, select **Songting Hotel**.
- **Condition b (train arrival):** If the lead guest's final intercity leg is a train (not flight, coach, or car), select **Yunbo Hotel**.
- **Condition d (arrival after 22:00):** If the hotel arrival is at or after 22:00 on the check-in date, select **Hechuan Hotel**.
- **Default:** If none of the above conditions apply, select **Qinglan Hotel**.

## Key Observations
- HT09/H01: Train arrival (b true) and arrival after 22:00 (d true) → Qinglan Hotel (conflict resolved by prioritizing b over d).
- HT09/H07: Train arrival (b true) and meeting before 09:00 (a true) → Yunbo Hotel (b overrides a).
- HT09/H20: Arrival after 22:00 (d true) → Hechuan Hotel.
- HT09/H06: Meeting before 09:00 (a true) → Songting Hotel (but feedback indicates incorrect, suggesting a conflict with other conditions).

