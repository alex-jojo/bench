# Infer an Ordered Hotel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Choose the contract hotel for a new itinerary under the current company’s policy. Knowing the winning hotel is enough; the evidence need not identify a unique rule or branch order.

## Possible Strategies

If the current company’s policy is supplied, evaluate its conditions in order and take the first true branch. Use the default only if none is true. If the policy is hidden, treat each verified historical result as a constraint on the full policy. Keep all policies that fit and compare their predictions for the target itinerary.

## Retrieved Lessons

- **Infer an Ordered Hotel Policy** and **Compose Exact-Profile Evidence** separate the winning label from the reason it won. A confirmed winner does not establish which condition fired, and a later condition may be true without winning. Use every verified record from the current instance, not just records similar to the target.
- **HT-ht01-h05** illustrates the strict time boundaries: 08:59 is early and 21:59 on check-in day is not late. **HT-ht01-h09** and **HT-ht01-h18** illustrate why a confirmed profile does not make train travel or a first visit sufficient. **HT-ht01-h04** illustrates a structural check: with only two false facts, three disjoint positive conditions cannot all be false.
- A retrieved summary can supply a candidate record to verify. A provisional title, example rule, or close itinerary match is not verified feedback.

## Execution Checklist

1. **Normalize each itinerary to the same six facts.** Use destination-local dates and times.
   - **a:** A meeting starts strictly before 09:00 on the morning after the scheduled check-in date. 09:00 does not qualify.
   - **b:** The lead guest’s final intercity leg into the destination is by train, high-speed or conventional. Coach, flight, and car do not qualify. Ignore local transfers such as a taxi from the station.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** Hotel arrival is at or after 22:00 on the scheduled check-in date. Compare the full date and time: 21:59 that day is false; 22:00 that day and 00:20 the next day for the same booked night are true.
   - **e:** This is the lead guest’s first visit to the destination city.
   - **f:** At least two people are traveling, including the lead guest.

2. **Record the evidence.** For each verified submission, retain the complete profile, submitted label, and feedback. Correct means the policy must select that label on that profile. Incorrect means it must select a different label; it does not identify which one. Do not count repeated summaries of the same record as separate observations.

3. **Cover the full policy space.** Partition the six facts into three ordered groups of sizes 1, 2, and 3 in any order, or three groups of size 2. Each fact occurs once. Use the single positive fact for a singleton; AND or OR for a pair; and all-AND, all-OR, `X AND (Y OR Z)`, or `X OR (Y AND Z)` for a triple, considering each choice of `X`. Assign the four hotel labels one-to-one to the three branches and the default. For each candidate, evaluate every verified record by first match and retain the candidate only if it satisfies every confirmation and exclusion.

4. **Verify and classify.** The all-false profile must reach the default. With one false fact, only the first two branches can win; with two false facts, the default cannot win. Evaluate the target under every surviving policy. If at least one survives and all select the same hotel, use its exact allowed label: Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel. If predictions differ, the choice is unresolved. If no policy survives, recheck fact extraction, feedback polarity, condition syntax, and branch order.

5. **Check the supplied target.** Its profile is `(true, true, true, false, true, false)` in a–f order. The 08:30 meeting qualifies, the taxi does not change the rail leg, exactly three nights qualify, and 19:30 is before the late-arrival cutoff. Two false facts rule out the default, but the profile alone does not identify the winning hotel.

## Cautions

The supplied itinerary does not state the company policy, and the retrieved summaries are not independently verified submissions in the current observation. Do not guess from hotel names, retrieval similarity, availability, budget, or the number of policies predicting a label. If additional verified evidence becomes available, prioritize profiles on which surviving policies predict different hotels. Do not use an uncertainty message as a hotel label.

Current observations and environment feedback always override this skill.