# Infer Email Priority from Policy Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one of P0, P1, P2, or P3 under the current organization’s policy. Distinguish a priority established by the evidence from a fallback guess required by a label-only interface.

## Possible Strategies
If the policy is given, apply it directly to the complete email. If it is hidden, filter every policy allowed by the public grammar against the available same-instance feedback. The target is resolved if at least one policy survives and every survivor gives the target the same label; the policy itself need not be unique.

## Retrieved Lessons
The ordered-policy and profile-feedback skills treat each historical submission independently: correct feedback confirms its submitted label for that exact profile, while incorrect feedback excludes only its submitted label. A profile description without the submitted label does not supply a usable confirmation or exclusion.

The concrete calibration records below list all true facts; all unlisted facts are false:
- H06: `c, d, f` excludes P1.
- H05: `c, d, e` confirms P2.
- H19: `c, d` confirms P2.
- H18: `a, b, c` excludes P2.

Use these records only for the organization and instance they describe. They do not establish individual triggers or show which condition won.

## Execution Checklist
1. Read the complete email and encode `a` = service failure, `b` = customer business affected, `c` = no workaround available, `d` = stated completion deadline, `e` = executive sender, and `f` = explicit request for urgent or immediate action. Assess failure, impact, and workaround separately. Any stated completion deadline counts; a request to follow the usual schedule makes `f` false even when work is blocked or the deadline is near.
2. For a hidden policy, partition the six facts into three nonempty ordered groups of at most three facts each. Use every fact exactly once. For a singleton use the fact itself; for a pair use AND or OR; for a triple use all AND, all OR, or `(X AND Y) OR Z` with each possible choice of `Z`. Assign the four distinct labels to the three conditions and the default in every possible order.
3. Evaluate each candidate on every calibration profile. Take the label of the first true condition, or the default only if all three are false. Discard any candidate that disagrees with a confirmation or returns an excluded label. If none survives, recheck the fact encoding, feedback provenance, and candidate grammar before drawing a conclusion.
4. Evaluate the target under the surviving policies. For the supplied COO email, only `b` is false: the outage did not affect the customer’s business. With only one false fact, at most one condition can be false, so the winner is first or second. This does not identify its label: the four supplied calibration records still allow all four labels for this target.
5. Use the agreed label when survivors agree. If they disagree, check any additional same-instance records, especially profiles on which the survivors predict different labels. If the interface requires one allowed label and no further evidence is available, a reproducible fallback is the most frequent target label across the enumerated candidates, counting each candidate once. With only the four calibration records above, that fallback is P2, not a confirmed result.

## Cautions
Priority rank does not determine condition order or the default. A similar email is not an exact-profile match, and a prediction on an unobserved profile is not feedback. Candidate frequency depends on how candidates are counted; it is not evidence that the organization chose its policy uniformly. The action space supplies only label values, not a way to query for additional evidence.

Current observations and environment feedback always override this skill.