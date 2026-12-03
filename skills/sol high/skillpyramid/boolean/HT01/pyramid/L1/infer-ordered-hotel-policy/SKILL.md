---
name: infer-ordered-hotel-policy
description: |
  Combine exact-profile feedback to identify compatible ordered hotel policies and report a hotel for a new itinerary only when those policies agree.
---

# Infer an Ordered Hotel Policy

## Purpose
Use independent historical observations to constrain one company’s hotel policy. Distinguish knowing which hotel wins for a profile from knowing which condition selected it or where that condition sits in the order.

## When to Use
Use when the current company selects a contract hotel by evaluating three ordered conditions followed by a default, and the historical observations come from that same company.

## Inputs / Expected Context
Use each historical itinerary, its submitted hotel label and feedback, and the new itinerary. Normalize them to the same six Boolean facts using destination-local dates and times:

- `a`: A meeting starts strictly before 09:00 on the morning after scheduled check-in. 08:59 qualifies; 09:00 does not.
- `b`: The lead guest’s final intercity leg into the destination city is by train, including conventional and high-speed trains. Coach, flight, and car do not qualify. Ignore local transfers after arrival.
- `c`: The booking covers at least three consecutive nights.
- `d`: Hotel arrival is at or after 22:00 on the scheduled check-in date. Compare full dates and times: 21:59 that day is false; 22:00 that day or 00:20 the next day for the same booked night is true.
- `e`: This is the lead guest’s first visit to the destination city.
- `f`: At least two people are on the trip, including the lead guest.

## Workflow
1. **Gather the child constraints.** Apply each child to its own historical profile. Correct feedback requires the submitted hotel; incorrect feedback excludes only that hotel. Use every record to test the shared policy, even if none matches the new itinerary.

   **Default and priority evidence**

   [reuse skill: HT-ht01-h01 | when: checking H01 | provides: exact Hechuan exclusion and unreachable default]  
   [reuse skill: HT-ht01-h02 | when: checking H02 | provides: all-false profile excluding Hechuan as default]  
   [reuse skill: HT-ht01-h04 | when: checking H04 | provides: confirmed Hechuan conditional win with unresolved priority]  
   [reuse skill: HT-ht01-h06 | when: checking H06 | provides: exact Hechuan exclusion with only the first two branches reachable]  
   [reuse skill: HT-ht01-h08 | when: checking H08 | provides: exact Hechuan exclusion and unreachable default]  
   [reuse skill: HT-ht01-h10 | when: checking H10 | provides: exact Yunbo exclusion with only the first two branches reachable]

   **Confirmed outcomes**

   [reuse skill: HT-ht01-h05 | when: checking H05 | provides: exact Qinglan confirmation with conditional and default alternatives]  
   [reuse skill: HT-ht01-h09 | when: checking H09 | provides: Qinglan confirmation for the solo late-arrival rail profile]  
   [reuse skill: HT-ht01-h12 | when: checking H12 | provides: Qinglan confirmation when only f is true]  
   [reuse skill: HT-ht01-h13 | when: checking H13 | provides: exact Qinglan confirmation without excluding later true conditions]  
   [reuse skill: HT-ht01-h14 | when: checking H14 | provides: Qinglan confirmation when only e is true]  
   [reuse skill: HT-ht01-h16 | when: checking H16 | provides: Yunbo confirmation when only b and f are true]  
   [reuse skill: HT-ht01-h18 | when: checking H18 | provides: Qinglan confirmation when only b and e are true]  
   [reuse skill: HT-ht01-h19 | when: checking H19 | provides: Qinglan confirmation when only a and b are true]  
   [reuse skill: HT-ht01-h20 | when: checking H20 | provides: Hechuan confirmation when only c, d, and e are true]

   **Additional exclusions**

   [reuse skill: HT-ht01-h03 | when: checking H03 | provides: Hechuan exclusion when only b and c are true]  
   [reuse skill: HT-ht01-h07 | when: checking H07 | provides: exact Hechuan exclusion without resolving default reachability]  
   [reuse skill: HT-ht01-h11 | when: checking H11 | provides: exact Songting exclusion without identifying the winner]  
   [reuse skill: HT-ht01-h15 | when: checking H15 | provides: Yunbo exclusion when only c and d are true]  
   [reuse skill: HT-ht01-h17 | when: checking H17 | provides: Songting exclusion when only b is true]

2. **Filter complete policies.** A valid policy uses each of the six facts exactly once across its three nonempty conditions. Each condition is one positive fact, two or three facts joined entirely by AND or entirely by OR, `X AND (Y OR Z)`, or `X OR (Y AND Z)`. Assign Songting Hotel, Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel one-to-one to the three conditions and the default. Evaluate conditions in order: the first true condition wins, and the default wins only if all three are false. Retain every valid policy consistent with all observations.

3. **Combine deductions without overgeneralizing.** The all-false profile reaches the default. Every false condition needs a false fact of its own because the conditions use disjoint positive facts. With one false fact, only the first or second condition can win; with two false facts, the default cannot win. H02 excludes Hechuan as the default, and H04 independently requires it to be conditional; therefore H20 is also a conditional Hechuan win. H12 and H14 together imply that either Qinglan is the default and neither singleton satisfies a condition on its own, or one Qinglan condition can be satisfied by `e` alone and by `f` alone. H02 by itself does not distinguish those two explanations.

4. **Classify by agreement.** Evaluate the new profile under every surviving policy. Return a single hotel if the survivors are nonempty and unanimous, even if they disagree about the winning condition. Otherwise, retain the distinct hotels selected by the survivors. If more evidence can be obtained, choose a profile on which the remaining policies actually disagree, such as an all-false profile for competing defaults or a one-fact change for competing triggers.

## Verification
Check cutoff times, scheduled check-in dates, the final intercity leg, and the full six-fact profile for each record. Replay the retained policies against all observations: each confirmed hotel must win and each rejected hotel must not win on its own profile. If none survive, recheck normalization, feedback polarity, condition syntax, and branch order rather than reporting a hotel.

## Constraints / Guardrails
Do not transfer an exact-profile confirmation or exclusion to a changed profile without support from the shared policy. A later condition can be true without winning. Treat example rules in child skills as illustrations, and statements about what is untested or unresolved as local to that child until checked against the other records. Do not rank alternatives by how many candidate policies select them; availability and budget do not break ties.

## Output
Return the exact contract hotel label when all compatible policies agree. If compatible policies disagree, report the remaining hotel labels and identify a profile that would distinguish them. If no policy survives verification, report the inconsistency without choosing a hotel.
