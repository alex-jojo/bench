---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
- If the lead guest's final intercity leg is a train (b = true), select Hechuan Hotel.
- Else, if the lead guest is visiting for the first time (e = true) and at least two travelers (f = true), select Hechuan Hotel.
- Else, if the meeting starts strictly before 09:00 on the day after check-in (a = true) and the lead guest has visited the city before (e = true), select Hechuan Hotel.
- Else, if the meeting starts strictly before 09:00 on the day after check-in (a = true) and the lead guest has not visited the city before (e = false), select Qinglan Hotel.
- Else, if the booking covers at least three consecutive nights (c = true), select Hechuan Hotel.
- Else, select Songting Hotel based on d (arrival after 22:00), e (first visit), and f (two travelers).
