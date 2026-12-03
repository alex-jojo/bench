# Infer the Company’s Contract Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify a business trip under a company-specific policy with three ordered conditions and a default. Identify the required hotel without assuming that the evidence uniquely identifies the entire policy.

## Possible Strategies
Apply the company’s policy directly if it is supplied. Otherwise, turn usable same-instance feedback into constraints on complete policies. Retain every compatible policy, evaluate the target itinerary under each, and check whether their hotel predictions agree.

## Retrieved Lessons
- **infer-ordered-hotel-policy:** Evaluate the first true condition, not the most specific one. Different policies can select the same hotel on the target without agreeing on the winning condition.
- **compose-exact-profile-evidence:** A correct submission fixes the label for its exact fact profile. An incorrect submission excludes only the submitted label for that profile. Use both kinds of feedback to test the shared policy, even when the historical profile differs from the target.
- **HT-ht01-h04** and **HT-ht01-h05:** A confirmed winner need not reveal the branch or its priority. In particular, H05’s example has a returning guest arriving at 21:59; it does not establish the outcome for a first-time guest arriving at 22:00. Treat retrieved examples as policy evidence only when their complete profile, label, feedback polarity, and current-instance provenance are established.

## Execution Checklist
1. Normalize the target and each usable historical itinerary in the same order:
   - **a:** A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 does not.
   - **b:** The lead guest’s final intercity leg into the destination is by train, conventional or high-speed. An intercity coach, flight, or car is false. Ignore local transfers after arrival.
   - **c:** The booking covers at least three consecutive nights.
   - **d:** Hotel arrival is at or after 22:00 on the scheduled check-in date. Compare full destination-local dates and times: 21:59 that day is false; 22:00 that day or 00:20 the next day for the same booked night is true.
   - **e:** This is the lead guest’s first visit to the destination city.
   - **f:** At least two people are traveling, including the lead guest.
2. If no explicit policy is supplied, consider every ordered partition of the six facts into three nonempty groups, each of size at most three. Use each fact exactly once. A singleton is a positive fact; groups of two or three allow all-AND or all-OR; groups of three also allow `X AND (Y OR Z)` and `X OR (Y AND Z)` with each choice of `X`. Assign the four hotel labels bijectively to the three ordered conditions and the default.
3. Evaluate each candidate on every usable historical profile. Keep it only if all confirmations match and all rejected labels differ from its predictions. A later condition may be true without winning. Use the default only if all three conditions are false.
4. Evaluate the target. As a sanity check, an all-false profile must reach the default. Each false condition needs a separate false fact, so with one false fact only the first two conditions can win; with two false facts the default cannot win. The example itinerary has profile `(true, false, true, true, true, true)`, which limits the winning position but does not name its hotel.
5. Use one exact allowed label only when the explicit policy determines it or a nonempty set of compatible policies unanimously predicts it: Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel. If predictions disagree, the label is unresolved. If none survive, recheck fact extraction, record provenance, feedback polarity, and policy enumeration before concluding the evidence is inconsistent.

## Cautions
Do not transfer a hotel label from a similar itinerary, treat an illustrative rule as the company’s policy, or break ties by counting candidate policies. Availability and budget do not distinguish the options. If more evidence becomes available, prioritize a profile on which the surviving policies predict different hotels.

Current observations and environment feedback always override this skill.