# Infer the Contract Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the contract hotel for a business trip. If the company’s policy is unknown, infer the target label from all legal policies consistent with the available evidence. A unique hotel does not require a uniquely determined policy.

## Possible Strategies
If the company policy is supplied, evaluate its three conditions in order and use the first true branch. Use the default only if all three are false. Otherwise, normalize the target and historical itineraries to the same six facts, filter legal policies against every usable same-company record, and compare their predictions for the target.

## Retrieved Lessons
The `infer-ordered-hotel-policy` and `compose-exact-profile-evidence` skills treat each historical submission as a constraint on one complete profile. Correct feedback requires the submitted label; incorrect feedback excludes only that label. A confirmed label does not identify the winning condition or rule out later conditions also being true.

Use explicit profile-and-feedback summaries from the current instance, not provisional titles or keyword matches. For this instance, the supplied summaries identify the following usable constraints. A letter set lists exactly the true facts; all unlisted facts are false.

- **Confirmed:** Hechuan Hotel for `{a,c,e,f}` and `{c,d,e}`; Qinglan Hotel for `{a,c,f}`, `{b,c,d}`, `{b,e}`, `{f}`, `{e}`, and `{a,b}`; Yunbo Hotel for `{b,f}`.
- **Excluded:** Hechuan Hotel for `{}` and `{b,c}`; Yunbo Hotel for `{c,d}`; Songting Hotel for `{b}`.

Omit summaries whose complete profile cannot be determined. Do not treat illustrative policies in the retrieved material as established rules.

## Execution Checklist
1. Normalize each itinerary using destination-local dates and times:
   - **a:** A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 does not.
   - **b:** The lead guest’s final intercity leg into the destination is by train, conventional or high-speed. Coach, flight, and car do not qualify. Ignore local transfers.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** The hotel arrival timestamp is at or after 22:00 on the scheduled check-in date. Exactly 22:00 qualifies, as does 00:20 the following day for the same booked night.
   - **e:** This is the lead guest’s first visit to the destination city.
   - **f:** At least two people are traveling, including the lead guest.
2. If inferring the policy, partition the six facts into three ordered, nonempty groups of one to three facts, using each fact exactly once. For each group, consider the permitted forms: a single positive fact; two or three facts joined entirely by AND or OR; or, for triples, `X AND (Y OR Z)` or `X OR (Y AND Z)`, trying each fact as `X`. Assign Songting Hotel, Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel one-to-one to the three positions and the default.
3. Test each candidate by first-match evaluation against every usable record. Retain it only if it matches every confirmation and avoids every excluded label on the corresponding profile. As sanity checks, the all-false profile must reach the default, and a profile with only two false facts cannot reach the default: each false condition requires a different false fact.
4. Evaluate the target under every surviving policy. For the supplied trip, the true facts are `{a,b,e,f}`: the 08:30 meeting and intercity train qualify, the one-night stay and 19:30 hotel arrival do not, and the lead guest is a first-time visitor traveling in a party of two. With the confirmed and excluded profiles above, every surviving policy selects **Yunbo Hotel**, although the branch order remains unresolved.
5. Use the exact allowed label when the survivor set is nonempty and unanimous. If survivors disagree, the target is underdetermined; any additional evidence is most useful on a profile where their predictions differ. If none survive, recheck fact extraction, record provenance, feedback polarity, grammar, and branch order before concluding that the evidence is inconsistent.

## Cautions
Do not pool evidence across companies or transfer an exact-profile result to a changed profile without evaluating the shared policy. If the retrieved summaries cannot be attributed to the current instance, do not use them as constraints; the itinerary alone does not identify a hotel. Do not break ties by counting surviving policies or by comparing hotel availability, budget, or campus access.

Current observations and environment feedback always override this skill.