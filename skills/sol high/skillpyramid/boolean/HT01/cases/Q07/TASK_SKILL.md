# Infer the Contract Hotel from Itinerary Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which contract hotel a company’s policy selects for a business trip. The hotel can be determined even if the full policy or its branch order remains unresolved.

## Possible Strategies
If the current company’s policy is explicit, apply it in order. Otherwise, convert the target and each in-scope historical itinerary to the same six-fact profile. Retain every valid policy that fits the historical feedback, then compare their predictions for the target. A historical record need not match the target to constrain the policy.

## Retrieved Lessons
**infer-ordered-hotel-policy** supplies the first-match model and the test for agreement across compatible policies. **compose-exact-profile-evidence** supplies the feedback rule: a confirmation requires the submitted label on that exact profile; a rejection excludes only that label. A confirmed winner does not establish which condition fired, its priority, or whether a later condition was also true.

The retrieved summaries provide the following profile-level evidence. Use it only for the instance to which the records belong. In this list, unlisted facts are false.

- **Qinglan Hotel confirmed:** `a,c,f` (H05); `b,c,d` (H09); `f` (H12); `e` (H14); `b,e` (H18); `a,b` (H19).
- **Hechuan Hotel confirmed:** `a,c,e,f` (H04); `c,d,e` (H20).
- **Yunbo Hotel confirmed:** `b,f` (H16).
- **Excluded labels:** Hechuan Hotel on the all-false profile (H02) and on `b,c` (H03); Yunbo Hotel on `c,d` (H15); Songting Hotel on `b` (H17).

H05 is a near match to the supplied trip, not an exact match: H05 has two travelers, while the lead guest travels alone here. Do not carry its label over without testing the shared policy.

## Execution Checklist
1. **Normalize the itinerary in `a,b,c,d,e,f` order.** Use destination-local dates and times.
   - `a`: A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 counts; 09:00 does not.
   - `b`: The lead guest’s final intercity leg into the destination is by train, conventional or high-speed. Coach, flight, and car do not count. Ignore local transfers after entering the city.
   - `c`: The booking covers at least three consecutive nights.
   - `d`: The local hotel arrival is at or after 22:00 on the scheduled check-in date. Compare full dates and times: 21:59 that day is false; 22:00 that day or 00:20 the following day for the same booked night is true.
   - `e`: This is the lead guest’s first visit to the destination city.
   - `f`: At least two people are traveling, including the lead guest.

   The supplied solo, returning coach traveler with three nights, a 21:59 arrival, and an 08:59 next-morning meeting has profile `(1,0,1,0,0,0)`.

2. **Build the valid policy set.** Partition the six facts into three ordered, disjoint groups of one to three facts. Use every fact exactly once. For each group, consider every permitted positive condition: a singleton; all AND or all OR for pairs or triples; and, for triples, `X AND (Y OR Z)` and `X OR (Y AND Z)` with each fact in turn as `X`. Assign the four allowed hotels one-to-one to the three ordered conditions and the default.

3. **Replay the evidence.** On each historical profile, take the label of the first true condition, or the default if none is true. Discard a policy if it misses a confirmation or predicts an excluded label. As structural checks, the all-false profile must reach the default, and a profile with fewer than three false facts cannot reach it: each false condition needs a false fact in its own group.

4. **Check agreement on the target.** Evaluate the target under every surviving policy. If the retrieved records listed above are in scope, they leave the conditions `a AND d` for Songting Hotel, `c AND e` for Hechuan Hotel, and `b AND f` for Yunbo Hotel in any order, with Qinglan Hotel as the default. All three conditions are false for the supplied target, so those records support **Qinglan Hotel**. Without applicable evidence or an explicit policy, the target profile alone does not establish a hotel.

5. **Use only a supported label.** When at least one policy survives and all survivors agree, use the exact allowed label. If they disagree, retain the candidate labels and, if further evidence is available, look for a profile on which the survivors predict different labels. If no policy survives, recheck normalization, feedback polarity, record scope, syntax, and branch order. The action space lists hotel labels only; it does not define an abstention action.

## Cautions
Do not mix records from different companies, reconstruct missing facts from partial summaries, or mistake illustrative conditions for policy evidence. Do not resolve disagreement by counting policies, using retrieval similarity, or favoring an option because of its position, availability, or price.

Current observations and environment feedback always override this skill.