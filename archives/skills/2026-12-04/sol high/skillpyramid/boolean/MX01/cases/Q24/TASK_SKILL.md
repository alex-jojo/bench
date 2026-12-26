# Infer Ordered Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one complete email as P0, P1, P2, or P3 under the current organization's first-match policy. If the policy is hidden, determine whether the available evidence uniquely identifies the target label, even if it does not uniquely identify the policy.

## Possible Strategies
Apply an explicit current policy directly. If the policy is hidden, look for confirmed feedback on the exact target profile, then test the available same-instance evidence against all compatible policies. Stop inferring once the target label is established; there is no need to resolve the entire policy. If compatible policies disagree, one-fact comparisons with existing records can help identify what remains unresolved.

## Retrieved Lessons
`infer-ordered-triage-policy` and `infer-policy-from-profile-feedback` distinguish label evidence from rule evidence. Correct feedback fixes the label for that complete profile. Incorrect feedback only excludes the submitted label for that profile: its branch could have been false, preempted, or an unreached default. Neither kind of feedback establishes a general trigger on its own.

When the detailed calibration records apply to the current instance, use these exact constraints, with bits in `abcdef` order:
- H06 (`MX-mx01-h06`): `001101` excludes P1.
- H05 (`MX-mx01-h05`): `001110` confirms P2.
- H18 (`MX-mx01-h18`): `111000` excludes P2.
- H19 (`MX-mx01-h19`): `001100` confirms P2.

These records constrain candidate policies, not neighboring profiles directly. A referenced record without a supplied outcome adds no constraint.

## Execution Checklist
1. **Read the whole email and encode six independent facts.** Set `a` for a reported service failure, `b` for an effect on the customer's business, `c` for no available workaround, `d` for a stated deadline for completing the work, `e` for an executive sender, and `f` for an explicit request for urgent or immediate action. Any stated completion deadline counts, however far away. A request to follow the usual schedule makes `f` false.
2. **Apply the policy if supplied.** Evaluate the three conditions in order and use the label of the first true condition. Use the default only if all three are false. If the policy is hidden, encode the historical profiles the same way and check for an exact-profile confirmation. Recheck any conflict before using it.
3. **Enumerate complete candidates when needed.** Partition the six facts into three ordered, nonempty groups of at most three facts, using each fact exactly once. For a singleton, use the positive fact. For a pair or triple, include all-AND and all-OR. For a triple, also include `(X AND Y) OR Z` for each choice of `Z`. Do not count permutations of operands within a commutative expression separately. Assign the four distinct labels to the three conditions and default in every ordering consistent with the supplied policy information.
4. **Filter and verify.** For each candidate, compute the first-match label for every historical profile. Keep it only if it matches every confirmation and avoids every exclusion. If none survive, recheck fact encoding, feedback scope and polarity, and the condition grammar rather than silently dropping a record.
5. **Check target agreement.** Evaluate the target under every survivor. A nonempty set of survivors predicting one label establishes that label. If several labels remain possible, consult existing observations where the survivors disagree; an unobserved prediction is not evidence. For the supplied COO email, the profile is `101011`: service failed, the customer's work was unaffected, no workaround or deadline was available, and the executive asked for immediate action. The four detailed calibrations alone leave all four target labels possible.
6. **Respect the label-only interface.** For a nonterminal observation, the available output is one of P0, P1, P2, or P3. If the interface requires one label before ambiguity can be resolved, a reproducible fallback is to choose the label predicted by the most distinct surviving candidates, breaking ties by the order of the supplied options. Treat this as an unverified guess, not a probability estimate or a policy finding. Historical records are offline evidence, not opportunities to test labels.

## Cautions
A service failure does not imply customer impact, and neither blocked work nor a near deadline implies explicit urgency. A request for a prompt reply is not itself a deadline for completing the work. Priority rank does not reveal condition order. A false positive-only condition needs at least one false fact; because the conditions are disjoint, fewer than three false facts rule out the default, but this does not identify the winning label.

Current observations and environment feedback always override this skill.