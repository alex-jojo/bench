# Infer the Contract Hotel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the exact hotel label required by a company’s three ordered conditions and default. The first true condition wins. Availability and budget do not distinguish the four options.

## Possible Strategies
Apply the current company’s policy directly if it is supplied. Otherwise, use verified feedback from the same instance to rule out incompatible policies. The full policy need not be uniquely identified: a hotel is determined if at least one compatible policy remains and every compatible policy selects that hotel for the target itinerary.

## Retrieved Lessons
- **infer-ordered-hotel-policy:** Evaluate whole policies in order. A confirmed hotel need not reveal its trigger or priority, and later conditions may be true without winning.
- **compose-exact-profile-evidence:** Correct feedback requires the submitted label for that exact profile. Incorrect feedback excludes only the submitted label for that profile. Test every verified record against the same candidate policy, even when its profile differs from the target.
- **HT-ht01-h09, HT-ht01-h05, HT-ht01-h04, and HT-ht01-h18:** These provisional descriptions illustrate exact-profile reasoning. Do not use their hotel names or example rules as verified current-instance evidence.

## Execution Checklist
1. Normalize the target and each verified historical itinerary into the same six Boolean facts. Use destination-local dates and times; do not silently treat missing information as false.
   - **a:** A meeting starts strictly before 09:00 on the morning after the scheduled check-in date. 08:59 qualifies; 09:00 does not.
   - **b:** The lead guest’s final intercity leg into the destination city is by train, including conventional and high-speed trains. Coach, flight, and car do not qualify. Ignore local transfers after arrival.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** Hotel arrival is at or after 22:00 on the scheduled check-in date. Compare the full date and time: 21:59 that day is false; 22:00 that day and 00:20 the following day for the same booked night are true.
   - **e:** This is the lead guest’s first visit to the destination city.
   - **f:** At least two people are on the trip, counting the lead guest.
2. If the policy is unknown, consider all ordered partitions of the six facts into three nonempty groups of at most three facts each. Each fact must appear exactly once. For one fact, use the fact itself; for two, consider AND and OR; for three, consider all-AND, all-OR, X AND (Y OR Z), and X OR (Y AND Z), trying each fact as X in the mixed forms. Assign Songting Hotel, Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel one-to-one to the three conditions and the default.
3. Evaluate each candidate on every verified record. Use the first true condition’s label, or the default only when all three conditions are false. Keep a candidate only if it matches every confirmation and avoids every excluded label on the corresponding exact profile.
4. Evaluate the target under the stated policy or every surviving candidate. The answer, when determined, is the exact allowed hotel label. If survivors disagree, distinguish insufficient evidence from the default outcome. If none survive, recheck fact extraction, feedback polarity, policy syntax, and condition order before concluding that the evidence is inconsistent.

## Cautions
- An all-false profile reaches the default. Each false condition requires at least one false fact of its own, so with only one false fact, only the first two conditions can win. This does not identify their hotel labels.
- The supplied itinerary has only **a** false: the 09:00 meeting is not early, the conventional train qualifies, and the three-night stay, 22:00 arrival, first visit, and two travelers satisfy **c–f**. The profile alone does not determine a hotel because no current policy or verified historical outcome is supplied.
- Do not extrapolate a hotel from a partially matching itinerary, break ties by counting candidate policies, or mix evidence across companies.

Current observations and environment feedback always override this skill.