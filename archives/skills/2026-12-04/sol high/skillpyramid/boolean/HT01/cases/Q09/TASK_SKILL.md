# Resolve the Contract Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify a business trip under the current company's ordered hotel policy. Identify the exact allowed hotel label when the evidence determines it, even if the full policy remains unknown.

## Possible Strategies
If the current policy is stated, evaluate its conditions in order and use the hotel assigned to the first true condition. Use the default only if all three conditions are false. If the policy is unstated, retain every legal policy consistent with verified same-instance feedback and compare their predictions for the current itinerary.

## Retrieved Lessons
- **infer-ordered-hotel-policy:** Agreement on the winning hotel is enough; compatible policies need not agree on the winning condition or the full branch order. A later true condition may be preempted by an earlier one.
- **compose-exact-profile-evidence:** Correct feedback confirms the submitted hotel for that exact six-fact profile. Incorrect feedback excludes only the submitted hotel for that profile. Apply all verified records jointly, even when none exactly matches the target.
- The provisional hotel examples illustrate how a confirmed outcome can fit several different rules, including a default. Do not treat an illustrative rule as the company's policy or carry a confirmed label to a changed profile.

## Execution Checklist
1. Normalize the target itinerary and each usable historical itinerary to the same six facts:
   - **a:** A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 is true; 09:00 and 09:10 are false.
   - **b:** The lead guest's final intercity leg into the destination city is by train, whether conventional or high-speed. A coach, flight, or car is false. Ignore local transfers.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** The expected or actual hotel arrival, as given, is at or after 22:00 on the scheduled check-in date. Compare destination-local dates as well as times: 21:59 that day is false; 22:00 that day and 00:20 the following day for the same booked night are true.
   - **e:** This is the lead guest's first visit to the destination city.
   - **f:** At least two people are traveling, including the lead guest.
2. If the current policy is explicit, preserve its condition order and hotel assignments. Otherwise, consider all ordered partitions of the six facts into three nonempty groups of one to three facts. Use each fact exactly once. For each group, consider the legal positive forms: a singleton; two or three facts joined entirely by AND or entirely by OR; or, for a triple, `X AND (Y OR Z)` and `X OR (Y AND Z)` with each possible choice of `X`. Assign the four hotels one-to-one to the three conditions and the default.
3. Evaluate each candidate in first-match order on every verified historical profile. Discard it if it disagrees with any confirmed label or predicts any excluded label on that record's profile. As a cross-check, the all-false profile must reach the default. Each false condition needs a different false fact, so with fewer than three false facts the default cannot win.
4. Evaluate the target under every surviving policy. If the set is nonempty and unanimous, the result is the exact allowed label: Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel. If predictions differ, the choice is underdetermined; if additional evidence is available, prioritize a profile on which survivors predict different hotels. If no policy survives, recheck fact extraction, record provenance, feedback polarity, condition syntax, and branch order.
5. As a normalization check, the supplied itinerary gives **(true, true, false, true, false, true)** in a–f order: an 08:20 meeting, train arrival, two nights, hotel arrival at 23:10 on check-in day, a returning lead guest, and two travelers. The target observation does not itself contain a company rule or historical feedback. The profile alone does not determine a hotel.

## Cautions
Do not assume retrieved examples are current-instance evidence without verifying their provenance. A partial profile match does not transfer a confirmation or exclusion. Do not fill missing facts with false, infer a hotel from availability or budget, or break disagreement by counting candidate policies. The allowed label list defines possible outputs, not evidence for any one label.

Current observations and environment feedback always override this skill.