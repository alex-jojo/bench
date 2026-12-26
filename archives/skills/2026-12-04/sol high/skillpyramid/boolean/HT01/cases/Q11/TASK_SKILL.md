# Infer the Required Contract Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the hotel required by a company’s first-match travel policy. The target hotel can be known even when the full policy, the winning condition, or its position is not uniquely determined.

## Possible Strategies
Normalize the target and every verified current-instance historical itinerary to the same six Boolean facts. Use the historical outcomes to filter the policies permitted by the public rules, then compare the hotels selected for the target across all surviving policies.

## Retrieved Lessons
`infer-ordered-hotel-policy` and `compose-exact-profile-evidence` show how to combine confirmations and exclusions without extending them beyond their exact profiles. Each record constrains the same policy independently, even if its profile differs from the target.

The provisional examples in `HT-ht01-h05`, `HT-ht01-h09`, and `HT-ht01-h18` illustrate why a confirmed hotel does not identify its trigger: it might have won through a condition or by default, and a later true condition might have been preempted. `HT-ht01-h04` illustrates a structural exception: with only two false facts, the default cannot win, because each of the three disjoint positive conditions needs a false fact of its own to be false. These examples are not themselves a current-company policy or verified feedback for the target.

## Execution Checklist
1. **Normalize each itinerary in `(a, b, c, d, e, f)` order.**
   - **a:** A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 does not.
   - **b:** The lead guest’s final intercity leg into the destination city is by train, conventional or high-speed. A coach, flight, or car is false. Ignore local transfers after city arrival.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** The destination-local hotel arrival date and time is at or after 22:00 on the scheduled check-in date. Compare full timestamps: 21:59 that day is false, while 22:00 or an after-midnight arrival for the same booked night is true.
   - **e:** This is the lead guest’s first visit to the destination city.
   - **f:** At least two people are traveling, including the lead guest.
2. **Attach feedback to the full profile it describes.** Correct feedback requires the submitted hotel for that profile. Incorrect feedback excludes only the submitted hotel for that profile. Use all verified current-instance records; do not borrow unverified outcomes from retrieved examples.
3. **Generate and filter candidate policies.** Partition all six facts into three ordered, nonempty groups of one to three facts, using each fact exactly once. For a singleton, use the positive fact. For a pair, try AND and OR. For a triple, try all-AND, all-OR, and both mixed forms, `X AND (Y OR Z)` and `X OR (Y AND Z)`, with each fact in turn as `X`. For every candidate, find the first true condition for each historical profile, using the default only when all three are false. Keep only one-to-one assignments of the four hotel labels to those four outcomes that satisfy every feedback record. As a sanity check, the all-false profile always reaches the default.
4. **Check agreement on the target.** If at least one candidate survives and all survivors select the same hotel, use that exact allowed label: Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel. If survivors disagree, keep the possible labels distinct; if more evidence is available, prioritize a profile on which they disagree. If none survives, recheck the facts, feedback polarity, condition syntax, label uniqueness, and evaluation order before concluding that the evidence is inconsistent.
5. **Verify the supplied itinerary.** One night, a 20:40 hotel arrival on check-in day, a flight followed by a local metro transfer, and a 14:00 meeting the next day make `a`, `b`, `c`, and `d` false. The first visit and three travelers make `e` and `f` true. This profile alone does not determine a hotel without a current policy or verified feedback.

## Cautions
Do not confuse the first true condition with the only true condition, or treat an incorrect submission as confirmation of any other hotel. Do not use candidate counts, availability, or budget to break ties. The action space supplies only the four allowed hotel labels; uncertainty and inconsistency are reasoning outcomes, not additional label values.

Current observations and environment feedback always override this skill.