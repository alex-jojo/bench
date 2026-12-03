---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Extract `a`–`f` before choosing. `a`: A meeting starts strictly before 09:00 on the morning after scheduled check-in. `b`: The lead guest's final intercity leg into the destination city was a train (high-speed or conventional); coach, flight, and car are false, and local transfers do not count. `c`: The booking covers at least three consecutive nights. `d`: The local hotel arrival date and time is at or after 22:00 on the scheduled check-in date, including arrival after midnight for that booked night. `e`: This is the lead guest's first visit to the destination city. `f`: At least two people are traveling, including the lead guest. Leave unreported facts unknown, not false.
2. Apply the company's three conditions in order. Use the hotel assigned to the first true condition, or the default if all three are false. An all-false fact profile necessarily reaches the default because the conditions use only positive facts.
3. If the policy is missing or incomplete, test only policies that match known company assignments and the public rules: each fact appears exactly once; each condition is a single fact, a two- or three-fact AND or OR, `X AND (Y OR Z)`, or `X OR (Y AND Z)`; and the three conditions and default map to four different hotels. Keep each historical trip, submission, and verdict together. A candidate must predict the submitted hotel on a confirmed trip and a different hotel on a rejected trip. For a partial trip record, require at least one completion of its unknown facts consistent with the verdict; assess each record independently. Transfer feedback to a branch assignment only if the trip is known to reach that branch. A verdict alone does not explain which condition fired or why a submission failed.
4. Treat the hotel as determined only if valid policies survive and all predict the same hotel across any fact values still unknown for the current trip. If no policy survives, recheck fact extraction, verdicts, and policy constraints. If predictions differ, state what remains unresolved or seek more evidence when the format permits. When one answer is required, submit one exact hotel name from the options; do not treat a tentative choice as confirmed.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Each verdict applies to its recorded itinerary. A rejection excludes the submitted hotel but does not identify the correct hotel. A confirmation establishes the hotel for that trip, not the selecting branch. For fully described trips below, any fact not listed as true is false; for partial records, unreported facts remain unknown.

- **H01:** First visit with one companion, inbound flight, two nights, 22:30 check-in-day hotel arrival, and an 08:30 next-morning meeting (`a,d,e,f` true). Hechuan Hotel was submitted and marked incorrect.
- **H02:** Returning solo guest, inbound flight, two nights, 20:30 check-in-day hotel arrival, and a 09:30 meeting (all six facts false). Hechuan Hotel was submitted and marked incorrect. This trip necessarily reached the default, so Hechuan Hotel cannot be the default; H02 alone does not identify the default hotel.
- **H03:** Returning solo guest, final high-speed train leg, three nights, 20:30 check-in-day hotel arrival, and a 09:30 meeting (`b,c` true). Hechuan Hotel was submitted and marked incorrect.
- **H04:** Hechuan Hotel was submitted and marked correct. Trip facts are not reported in the supplied summary.
- **H05, H09, H13:** Qinglan Hotel was submitted and marked correct on each of these three independent trips. Their facts are not reported in the supplied summary.
- **H06:** First visit with one companion, final high-speed train leg, three nights, 19:30 check-in-day hotel arrival, and an 08:30 next-morning meeting (`a,b,c,e,f` true). Hechuan Hotel was submitted and marked incorrect.
- **H07:** First visit with two travelers, inbound flight, two nights, 20:30 hotel arrival before the cutoff, and an 08:30 next-morning meeting (`a,e,f` true). Hechuan Hotel was submitted and marked incorrect.
- **H08:** First visit by a solo guest, inbound flight, four nights, 00:20 next-day hotel arrival for the booked night, and an 08:45 next-morning meeting (`a,c,d,e` true). Hechuan Hotel was submitted and marked incorrect.
- **H10:** Repeat visit with a colleague, final intercity train, five nights, 23:10 check-in-day hotel arrival, and an 08:20 next-morning meeting (`a,b,c,d,f` true). Yunbo Hotel was submitted and marked incorrect.
- **H11:** First visit with two travelers, final high-speed train followed by a local taxi, three nights, 20:30 check-in-day hotel arrival, and a 09:30 meeting (`b,c,e,f` true). Songting Hotel was submitted and marked incorrect.
- **H12:** Only `f` was true. Qinglan Hotel was submitted and marked correct. This record alone does not distinguish a condition made true by `f` from the default.
- **H14:** The lead guest traveled alone on a first visit (`e=true`, `f=false`). Qinglan Hotel was submitted and marked correct.
- **H15:** Returning solo guest, inbound flight, three nights, 22:30 hotel arrival, and a 09:30 meeting (`c,d` true). Yunbo Hotel was submitted and marked incorrect.
- **H16:** Yunbo Hotel was submitted and marked correct. Trip facts are not reported in the supplied summary.
- **H17:** Returning solo guest, final high-speed train followed by a local taxi, one night, 19:30 hotel arrival, and a 09:30 meeting (only `b` true). Songting Hotel was submitted and marked incorrect.
- **H18:** The trip included train travel and a first visit (`e=true`); the summary does not establish whether the train was the final intercity leg. Qinglan Hotel was submitted and marked correct.
- **H19:** The lead guest's final intercity leg was a high-speed train (`b=true`). Qinglan Hotel was submitted and marked correct.
- **H20:** The final intercity leg was a flight, followed by a local taxi (`b=false`); the 23:00 hotel arrival met the late cutoff (`d=true`), and the 09:30 meeting did not meet the early cutoff (`a=false`). Hechuan Hotel was submitted and marked correct.

## References
Consult a linked note when its description applies to the trip.
