# Infer a Company’s Contract Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the required contract hotel under a policy with three ordered conditions and a default. Establish the hotel for the target itinerary without requiring the full policy to be uniquely determined.

## Possible Strategies
Translate each itinerary into the same six Boolean facts. Use verified same-instance feedback to filter complete legal policies, then compare their predictions for the target. If more evidence is available and the surviving policies disagree, look for a profile on which they predict different labels.

## Retrieved Lessons
`infer-ordered-hotel-policy` contributes first-match evaluation and prediction by agreement: knowing the winning label does not require knowing its trigger or priority. `compose-exact-profile-evidence` contributes joint filtering: a confirmation fixes the label on its exact profile; a rejection excludes only the submitted label on that profile. Both constrain the shared policy even when the historical profile differs from the target.

The provisional H09, H05, H04, and H18 examples illustrate why a hotel observed for one profile does not carry over to another. A winning branch can preempt later true branches, and a confirmed result may not distinguish a conditional win from the default. Do not treat provisional skill descriptions or illustrative policies as verified feedback for the current instance.

## Execution Checklist
1. **Normalize the target and each verified historical itinerary in `a,b,c,d,e,f` order.**
   - `a`: A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 does not.
   - `b`: The lead guest’s final intercity leg into the destination is by train, conventional or high-speed. Coach, flight, and car do not qualify. Ignore local transfers such as a taxi to the hotel.
   - `c`: The booking covers at least three consecutive nights.
   - `d`: The destination-local hotel arrival is at or after 22:00 on the scheduled check-in date. Compare the full date and time: 21:59 that day is false; 22:00 that day or 00:20 the next day for the same booked night is true.
   - `e`: This is the lead guest’s first visit to the destination city.
   - `f`: At least two people are traveling, including the lead guest.
2. **Consider every legal policy.** Partition the six facts into three ordered, nonempty groups of at most three, using each fact exactly once. For each group, consider the legal expressions: a single positive fact, all AND, all OR, or, for a triple, `X AND (Y OR Z)` or `X OR (Y AND Z)` with each possible choice of `X`. Assign Songting Hotel, Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel one-to-one to the three branches and the default.
3. **Replay the verified feedback.** Evaluate each policy in order and take the first true branch, or the default if none is true. Keep a policy only if it predicts every confirmed label and avoids every rejected label on the corresponding profile. As sanity checks, an all-false profile always takes the default, and an all-true profile always takes the first branch.
4. **Check the target predictions.** The supplied itinerary has all six facts true: an 08:30 meeting the next morning, high-speed rail into the city, three consecutive nights, 23:00 hotel arrival on check-in day, a first visit, and two travelers. This identifies the first branch but not its hotel. The current observation supplies no verified historical feedback that fixes its label.
5. **Use the allowed output values.** Return exactly one allowed hotel label when at least one policy survives and every survivor predicts that label. If survivors disagree, retain the possible labels as unresolved. If none survive, recheck facts, feedback polarity, and policy syntax before treating the evidence as inconsistent. Neither situation justifies a label.

## Cautions
Do not pool feedback from different companies, infer a label from option order, or rank alternatives by how many policies predict them. Availability and budget do not distinguish these hotels. Do not treat missing itinerary facts as false or offer an uncertainty message as a hotel label.

Current observations and environment feedback always override this skill.