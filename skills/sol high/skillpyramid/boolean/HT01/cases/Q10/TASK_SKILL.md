# Infer the Company's Contract Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Infer which hotel the current company's policy selects for a new itinerary. A hotel can be determined even when the exact policy or branch order remains unknown.

## Possible Strategies
Normalize the target and each same-instance historical itinerary to six Boolean facts. Treat every historical confirmation or rejection as a constraint on one shared policy. Keep all legal policies that satisfy those constraints, then compare their predictions for the target.

## Retrieved Lessons
- **infer-ordered-hotel-policy:** Test complete policies, including branch order and default. A true condition does not select its hotel if an earlier condition is true.
- **compose-exact-profile-evidence:** A confirmation establishes the label only for that exact profile. A rejection excludes only the submitted label. Records that differ from the target can still constrain the shared policy.
- **HT-ht01-h09, HT-ht01-h05, HT-ht01-h18, and HT-ht01-h04:** Use explicit profiles and feedback from the detailed records, not their provisional titles or example rules. A confirmed label alone does not identify the winning condition.

## Execution Checklist
1. **Normalize each itinerary in `a–f` order.**
   - `a`: A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 is true; 09:00 and 09:10 are false.
   - `b`: The lead guest's final intercity leg into the destination city is by train, conventional or high-speed. Coach, flight, and car are false. Ignore local transfers.
   - `c`: The booking covers at least three consecutive nights.
   - `d`: Local hotel arrival is at or after 22:00 on the scheduled check-in date. Compare the full date and time: 21:59 that day is false; 22:00 that day and 00:20 the next day for the same booked night are true.
   - `e`: This is the lead guest's first visit to the destination city.
   - `f`: At least two people are traveling, including the lead guest.
2. **Collect usable feedback.** For each same-instance record, capture the complete profile, submitted label, and feedback polarity. Correct means the policy must predict that label; incorrect means it must predict a different label. Do not reconstruct missing facts from a record title or an example condition.
3. **Generate and filter legal policies.** Partition the six facts into three ordered, disjoint groups of one to three facts, using each fact exactly once. For each group, consider the allowed forms: a single positive fact, plain AND or OR, or, for three facts, `X AND (Y OR Z)` and `X OR (Y AND Z)` with each fact considered as `X`. Assign Songting Hotel, Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel one-to-one to the three conditions and the default. For each record, evaluate the first true condition, or the default if all are false. Discard a policy if it violates any usable feedback.
4. **Check target agreement.** Select the exact allowed hotel label only if the surviving set is nonempty and unanimous. If survivors disagree, retain the possible labels rather than guessing. If none survive, recheck the dates, fact profiles, feedback polarity, policy syntax, and branch order.
5. **Verify against the supplied instance.** The target has only `b`, `c`, and `e` true. In the detailed same-instance evidence below, unlisted facts are false:
   - Qinglan Hotel confirmed: H05 (`a,c,f`), H09 (`b,c,d`), H12 (`f`), H14 (`e`), H18 (`b,e`), H19 (`a,b`).
   - Hechuan Hotel confirmed: H04 (`a,c,e,f`), H20 (`c,d,e`). Yunbo Hotel confirmed: H16 (`b,f`).
   - Hechuan Hotel excluded: H02 (all false), H03 (`b,c`). Yunbo Hotel excluded: H15 (`c,d`). Songting Hotel excluded: H17 (`b`).
   
   With these records, the surviving policies differ only in branch order: `a AND d` selects Songting Hotel, `b AND f` selects Yunbo Hotel, `c AND e` selects Hechuan Hotel, and Qinglan Hotel is the default. Only `c AND e` is true on the target, so the agreed label is **Hechuan Hotel**.

## Cautions
Do not carry these records or the inferred rules to a different company. A near match is not an exact match: H18 lacks `c`, so its Qinglan confirmation does not settle this target. The all-false profile must reach the default; with only one false fact, only the first two branches can win, since each false condition needs a separate false fact. Do not break ties by counting policies or by using option order, campus, availability, or budget.

Current observations and environment feedback always override this skill.