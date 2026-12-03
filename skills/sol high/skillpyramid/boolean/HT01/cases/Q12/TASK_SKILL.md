# Infer the Contract Hotel from Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the current company’s ordered travel policy to a new itinerary. If the policy is hidden, use historical feedback from the current instance to determine whether the itinerary has a unique hotel label. A unique label does not require identifying the full policy.

## Possible Strategies
- If the current policy is stated, evaluate its conditions in order and use the first true condition’s hotel. Use the default only when all three conditions are false.
- If the policy is hidden, normalize the target and historical itineraries to the same six facts. Retain every legal policy consistent with the historical feedback, then compare those policies’ predictions for the target.

## Retrieved Lessons
- **infer-ordered-hotel-policy** contributes complete-policy filtering and prediction by agreement. The all-false profile reaches the default. Because conditions use disjoint positive facts, each false condition needs a different false fact. With just one false fact, only the first or second branch can win; with two false facts, the default cannot win.
- **compose-exact-profile-evidence** contributes the distinction between confirmation and exclusion: correct feedback requires the submitted label on that profile; incorrect feedback rules out only that label. Combine records by testing them against the same complete policy, not by transferring a label to a similar itinerary.
- **HT-ht01-h09**, **HT-ht01-h05**, and **HT-ht01-h18** illustrate that a confirmed label need not reveal a trigger, priority, or whether the default won. **HT-ht01-h04** illustrates how a profile can rule out the default without identifying the winning branch’s position. Use these as reasoning patterns; do not treat provisional examples as current-instance records without verified provenance.

## Execution Checklist
1. **Normalize each itinerary in `a`–`f` order.** Use destination-local dates and times.
   - `a`: A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 and later do not.
   - `b`: The lead guest’s final intercity leg into the destination city is by train, including high-speed and conventional trains. An intercity coach, a flight, or a car does not qualify. Ignore local transfers such as the metro.
   - `c`: The booking covers at least three consecutive nights.
   - `d`: Hotel arrival is at or after 22:00 on the scheduled check-in date. Compare the full date and time: 21:59 that day is false; 22:00 that day and 00:20 the following day for the same booked night are true.
   - `e`: This is the lead guest’s first visit to the destination city.
   - `f`: At least two people are traveling, including the lead guest.

   The supplied target has profile `(false, true, false, false, true, true)`: the meeting is at 14:00, the final intercity leg is by high-speed train, the booking is for one night, arrival is at 20:40 on check-in day, the visit is the lead guest’s first, and three people are traveling. This establishes the facts, not the hotel.
2. **Construct the candidate policies if no policy is stated.** Partition the six facts into three ordered groups, using each fact exactly once. Consider group sizes `(2, 2, 2)` and every ordering of `(1, 2, 3)`. A singleton is the fact itself. For two facts, consider AND and OR. For three, consider all-AND, all-OR, and both mixed forms `X AND (Y OR Z)` and `X OR (Y AND Z)`, trying each fact as `X`. Assign Songting Hotel, Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel one-to-one to the three branches and the default.
3. **Filter against all verified current-instance records.** For each candidate, compute the first-match label for each record. Keep the candidate only if it matches every confirmed submission and differs from every rejected submission. Include records whose fact profiles differ from the target.
4. **Verify and select the output.** Check the fact profiles, feedback polarity, condition syntax, label assignments, and branch order. If at least one candidate survives and all survivors choose the same hotel for the target, return that exact allowed label. If survivors disagree, the evidence is insufficient; keep track of the possible labels without guessing. If none survive, recheck the inputs and policy construction before treating the evidence as inconsistent. If further evidence is available, prioritize a profile on which surviving policies predict different labels.

## Cautions
A first-match win does not imply later conditions were false. A rejected submission is not a confirmation of any other label, and an exact-profile result does not automatically transfer when even one fact changes. Do not break ties by counting policies, using hotel availability or budget, or treating the default as a fallback for missing evidence. The supplied target observation contains no explicit company policy or historical submissions; its fact profile alone cannot justify a hotel label.

Current observations and environment feedback always override this skill.