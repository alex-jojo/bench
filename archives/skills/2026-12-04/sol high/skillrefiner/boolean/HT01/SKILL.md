---
name: hotel-booking
description: Choose the contract hotel for a company business trip.
---

## Booking Procedure
Convert the itinerary to the six-fact profile `(a, b, c, d, e, f)`:

- **a:** A meeting starts strictly before 09:00 on the morning after the scheduled check-in date. 08:59 counts; 09:00 does not.
- **b:** The lead guest's final intercity leg into the destination city is by train, including high-speed and conventional trains. A coach, flight, or car does not count. Ignore local transfers after arrival.
- **c:** The booking covers at least three consecutive nights.
- **d:** The local hotel arrival is at or after 22:00 on the scheduled check-in date. An arrival after midnight for that same booked night counts; 21:59 on the check-in date does not.
- **e:** This is the lead guest's first visit to the destination city.
- **f:** At least two people are on the trip, including the lead guest.

Submit one exact hotel name from the options.

## Company Evidence
Use only observations for the current company. If all six facts match a confirmed observation, submit its exact hotel name. An incorrect submission rules out only the submitted hotel for that observation; it does not confirm any other hotel.

A confirmed match establishes the hotel for that profile, not necessarily which condition fired or whether the default applied. If fewer than three facts are false, the default is impossible: each failed positive condition needs its own false fact because the conditions share no facts. Since the four outcomes map to different hotels, a hotel established as a condition outcome on one profile cannot be the default on another profile for the same company.

If there is no confirmed exact match, use the observations together to narrow down the possible company rules. Keep only rules consistent with the confirmed hotels and ruled-out submissions. For each remaining rule, use the hotel for the first true condition, or the default if all three conditions are false. Treat the hotel, condition priority, and default as established only where the remaining rules agree.

## References
Consult a linked note when its description applies to the trip.
