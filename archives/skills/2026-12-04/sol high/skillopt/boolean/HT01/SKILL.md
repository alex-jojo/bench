

### Filter candidate policies when the policy is missing
Consider only ordered conditions and hotel assignments allowed by the shared rules. Use historical feedback only from observations known to share the target policy. A confirmed submission requires that label for its observation; a rejected submission excludes only that label for its observation. A target label is determined only if at least one candidate survives and every surviving candidate predicts the same hotel for the current itinerary. If candidates disagree, ask for the missing policy or report that the label is underdetermined when the format permits. If a label is mandatory and candidates survive, choose only from their predicted labels without treating the choice as verified. If no candidates survive, recheck the fact extraction and evidence rather than claiming a label was inferred.

### Separate itinerary facts from the company policy
Extract the six facts using the exact public definitions. Check whether the current company’s ordered conditions, hotel assignments, and default assignment are given. Apply the first true condition; use the default only if all three conditions are false. The shared syntax determines how to evaluate a policy, not which policy applies. Hotel names and option order do not reveal the assignments. Even when all six facts are false and the default branch is certain, its hotel is unknown unless the assignment is given or can be inferred.

### Itinerary fact checklist
- **a:** A meeting starts strictly before 09:00 on the morning after scheduled check-in, in destination-local time.
- **b:** The lead guest’s final intercity leg into the destination city is by conventional or high-speed train. Coach, flight, and car do not count; ignore local transfers.
- **c:** The booking covers at least three consecutive nights.
- **d:** The hotel arrival is at or after 22:00 local time on the scheduled check-in date. An after-midnight arrival for the same booked night counts as late.
- **e:** This is the lead guest’s first visit to the destination city.
- **f:** At least two people are traveling, including the lead guest.

- Preserve the grouping of AND and OR, and return the exact allowed hotel label. An undisclosed condition is unknown, not false.
