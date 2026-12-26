# Infer the Contract Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the hotel required by the current company’s ordered travel policy. All four hotels are available and within budget, so neither availability nor price distinguishes them.

## Possible Strategies
Apply the company’s policy directly if it is stated. Otherwise, use exact-profile feedback to filter the set of valid policies. Compare the hotels those policies select for the new itinerary: agreement on the hotel is enough, even if the policies disagree about branch order.

## Retrieved Lessons
*infer-ordered-hotel-policy* and *compose-exact-profile-evidence* show how to combine independent confirmations and exclusions under one first-match policy. A confirmation identifies the winner for an exact profile, not necessarily the condition that fired. A rejection excludes only the submitted hotel for that profile. A true later condition may have been preempted.

The contents of *HT-ht01-h05*, *HT-ht01-h09*, *HT-ht01-h04*, and *HT-ht01-h18* provide exact confirmations that were not present in their descriptions. For this instance, the retrieved contents supply the following usable constraints. Only the listed facts are true in each profile; “none” means all six are false.

- **Qinglan Hotel confirmed:** H05: a, c, f; H09: b, c, d; H12: f; H14: e; H18: b, e; H19: a, b.
- **Hechuan Hotel confirmed:** H04: a, c, e, f; H20: c, d, e.
- **Yunbo Hotel confirmed:** H16: b, f.
- **Exclusions:** H02: none excludes Hechuan Hotel; H03: b, c excludes Hechuan Hotel; H15: c, d excludes Yunbo Hotel; H17: b excludes Songting Hotel.

These constraints are specific to this company’s instance. Example rules that fit individual records are not verified policy clauses.

## Execution Checklist
1. Normalize the current itinerary and every usable historical record to the same six facts:
   - **a:** A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 does not.
   - **b:** The lead guest’s final intercity leg into the destination city is by train, including high-speed and conventional trains. Coach, flight, and car are false. Ignore local transfers.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** Hotel arrival is at or after 22:00 on the scheduled check-in date. Compare full destination-local dates and times: 21:59 that day is false; 22:00 that day or 00:20 the next day for the same booked night is true.
   - **e:** This is the lead guest’s first visit to the destination city.
   - **f:** At least two people are on the trip, including the lead guest.
2. If the policy is not stated, consider all ordered partitions of the six facts into three nonempty groups of at most three facts. Each fact appears exactly once. For each group, consider every permitted condition: a single positive fact; all AND or all OR for two or three facts; and, for triples, X AND (Y OR Z) and X OR (Y AND Z), trying each fact as X. Assign the four allowed hotels one-to-one to the three conditions and the default.
3. Evaluate each candidate policy on every verified record, including profiles that differ from the current trip. Use the first true condition; use the default only if all three are false. Retain a candidate only if it matches every confirmation and avoids every excluded label on its own profile. As a check, the all-false profile always reaches the default, while a profile with only two false facts cannot: each false condition requires a different false fact.
4. Evaluate the current profile under the stated policy or every surviving candidate. Select a label only if the result is determined. Use the exact allowed value: Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel.
5. Cross-check this instance: 09:00 and intercity coach make a and b false; three nights, 22:00 arrival, a first visit, and two travelers make c, d, e, and f true. The usable constraints above leave all six orders of a AND d → Songting Hotel, c AND e → Hechuan Hotel, and b AND f → Yunbo Hotel, with Qinglan Hotel as the default. Only c AND e is true for this trip, so every surviving order selects **Hechuan Hotel**.

## Cautions
Do not infer missing fact values from partial summaries, mix records across companies, or carry an exact-profile result over to a changed itinerary without testing the policy. If no candidates survive, recheck the profiles, feedback polarity, syntax, and branch order before treating the evidence as inconsistent. If candidates survive but predict different hotels, the evidence is insufficient; do not resolve the ambiguity by counting candidates or using retrieval rank.

Current observations and environment feedback always override this skill.