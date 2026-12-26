---
name: compose-exact-profile-evidence
description: |
  Combine independent exact-profile observations to constrain a shared first-match policy and predict a label only when all compatible policies agree.
---

# Compose Exact-Profile Evidence

## Purpose
Use observation-level skills to constrain a shared ordered policy. Keep knowing the label for a profile separate from knowing which branch selected it, what triggered that branch, or where it sits in the order.

## When to Use
Use when historical submissions and a new case are governed by the same policy, and the policy’s allowed condition syntax, evaluation order, default behavior, and labels are known.

## Inputs / Expected Context
Provide the historical cases, each submitted label and its feedback, the new case, and the policy specification. Normalize every case to the same complete fact profile. For the hotel benchmark, use the current company’s records and the six public Boolean facts, including the destination-local time cutoffs and the lead guest’s final intercity leg.

## Workflow
1. **Gather independent constraints.** A confirmation requires the submitted label on that exact profile. A rejection excludes only that label on that exact profile. Include every record in the joint test, even when its profile differs from the new case. For the supplied hotel records, use these observation skills:

   [reuse skill: HT-ht01-h01 | when: checking H01 | provides: exact exclusion and unreachable default]  
   [reuse skill: HT-ht01-h02 | when: checking H02 | provides: all-false profile and default exclusion]  
   [reuse skill: HT-ht01-h03 | when: checking H03 | provides: exact exclusion without identifying the winner]  
   [reuse skill: HT-ht01-h04 | when: checking H04 | provides: confirmed conditional win with unresolved priority]  
   [reuse skill: HT-ht01-h05 | when: checking H05 | provides: exact confirmation with branch and default alternatives]  
   [reuse skill: HT-ht01-h06 | when: checking H06 | provides: exact exclusion and reachability limited to the first two branches]  
   [reuse skill: HT-ht01-h07 | when: checking H07 | provides: exact exclusion without resolving default reachability]  
   [reuse skill: HT-ht01-h08 | when: checking H08 | provides: exact exclusion and unreachable default]  
   [reuse skill: HT-ht01-h09 | when: checking H09 | provides: exact confirmation for the solo late-arrival rail profile]  
   [reuse skill: HT-ht01-h10 | when: checking H10 | provides: exact exclusion and reachability limited to the first two branches]  
   [reuse skill: HT-ht01-h11 | when: checking H11 | provides: exact exclusion without identifying the winner]  
   [reuse skill: HT-ht01-h12 | when: checking H12 | provides: confirmation when only f is true]  
   [reuse skill: HT-ht01-h13 | when: checking H13 | provides: exact confirmation without excluding later true branches]  
   [reuse skill: HT-ht01-h14 | when: checking H14 | provides: confirmation when only e is true]  
   [reuse skill: HT-ht01-h15 | when: checking H15 | provides: exact exclusion that does not extend to partial matches]  
   [reuse skill: HT-ht01-h16 | when: checking H16 | provides: confirmation when only b and f are true]  
   [reuse skill: HT-ht01-h17 | when: checking H17 | provides: exclusion when only b is true]  
   [reuse skill: HT-ht01-h18 | when: checking H18 | provides: confirmation when only b and e are true]  
   [reuse skill: HT-ht01-h19 | when: checking H19 | provides: confirmation when only a and b are true]  
   [reuse skill: HT-ht01-h20 | when: checking H20 | provides: confirmation when only c, d, and e are true]

2. **Compose the constraints through policy inference.** Pass the observation-level evidence to the domain inference skill. Retain all complete, valid policies that satisfy every confirmation and exclusion under first-match evaluation. A later true branch may be preempted; the default wins only when every condition is false.

   [reuse skill: infer-ordered-hotel-policy | when: combining the hotel observations or evaluating a new itinerary | provides: six-fact normalization, joint filtering of valid ordered policies, and prediction by agreement]

3. **Test agreement on the new profile.** Compare the labels selected by the surviving policies, not their branch explanations. A single label is justified only when at least one policy survives and all survivors select that label. If they disagree and further evidence is available, seek a profile on which they actually predict different labels.

## Verification
Check the full profiles and feedback polarity, then replay each retained policy against every observation. For the hotel benchmark, verify the allowed positive condition syntax, exactly one use of each fact across the three conditions, and a distinct label for each condition and the default. As structural checks, the all-false profile must reach the default; with one false fact only the first two branches can win, and with two false facts the default cannot win. If no policy survives, recheck normalization, feedback, syntax, and branch order before reporting inconsistency.

## Constraints / Guardrails
Do not pool observations from different policies or carry a local confirmation or exclusion to a changed profile without joint policy support. Treat example conditions as illustrations and a child skill’s unresolved alternatives as local to its record. Do not break ties by counting policies or by using hotel availability or budget.

## Output
Return the exact label if the surviving policies are nonempty and unanimous. Otherwise, report the possible labels and, when useful, a profile that distinguishes them. If no valid policy survives verification, report the inconsistency without choosing a label.
