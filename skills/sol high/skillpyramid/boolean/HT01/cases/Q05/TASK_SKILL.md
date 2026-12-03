# Infer the Contract Hotel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which hotel a company’s three-condition, first-match policy selects for an itinerary. The target hotel can be determined even when the full policy is not uniquely known.

## Possible Strategies
Normalize each itinerary to the same six Boolean facts. If the company’s policy is given, apply it directly. Otherwise, retain every valid policy that fits the known feedback and compare their predictions for the target.

## Retrieved Lessons
- **infer-ordered-hotel-policy:** Evaluate conditions in order. A later condition can be true without winning, and the default applies only when all three conditions are false. An all-false profile always reaches the default. Since the conditions use disjoint positive facts, fewer than three false facts make the default unreachable.
- **compose-exact-profile-evidence:** Correct feedback requires the submitted label for that exact profile; incorrect feedback excludes only that label for that profile. Use every verified same-company record to constrain the policy, even if it does not match the target. The H05 and H09 examples illustrate why a confirmed outcome alone establishes neither its trigger nor its priority.

## Execution Checklist
1. Extract the facts in `a, b, c, d, e, f` order using destination-local dates and times:
   - **a:** A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 does not.
   - **b:** The lead guest’s final intercity leg into the city is by train, conventional or high-speed. Coach, flight, and car do not qualify. Ignore later local transfers.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** Hotel arrival is at or after 22:00 on the scheduled check-in date. Compare the full date and time: 21:59 that day is false; 22:00 or an after-midnight arrival for the same booked night is true.
   - **e:** This is the lead guest’s first visit to the destination city.
   - **f:** At least two people are traveling, counting the lead guest.
2. For an inferred policy, consider every ordered partition of the six facts into three nonempty groups of at most three facts. For each group, consider a single positive fact, a two- or three-fact all-AND or all-OR condition, or a three-fact mixed condition of the form `X AND (Y OR Z)` or `X OR (Y AND Z)`, trying each choice of `X`. Assign the four allowed hotels one-to-one to the three conditions and the default.
3. Replay each candidate on all verified records. Keep it only if its first-match result agrees with every confirmation and avoids every excluded label. If none survive, recheck fact extraction, feedback polarity, record provenance, condition syntax, and priority order.
4. Evaluate the target under every surviving policy. If at least one survives and all agree, use the exact allowed label: Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel. If they disagree, retain the distinct predictions rather than treating one as established. If further evidence is available, prioritize a profile on which survivors disagree.

## Cautions
For the supplied itinerary, only **a** is true: the meeting is at 08:45, the flight is the final intercity leg despite the metro transfer, and the booking is one night with a 20:40 arrival, a returning lead guest, and no companions. That profile alone does not determine a hotel. Use a retrieved example as evidence only if its complete profile, feedback, and connection to the current policy are established; a skill title naming a hotel is not feedback. Do not use availability, budget, or the number of surviving policies as a tiebreaker.

Current observations and environment feedback always override this skill.