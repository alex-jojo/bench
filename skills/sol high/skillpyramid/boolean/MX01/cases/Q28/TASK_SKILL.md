# Infer Email Priority from an Ordered Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one complete email by applying the current organization's policy or, if the policy is hidden, by checking what all policies consistent with the available evidence predict.

## Possible Strategies
- **Policy supplied:** Extract the six facts and evaluate the conditions in the stated order. Use the label for the first true condition, or the default if none is true.
- **Policy hidden:** Check for feedback on the exact six-fact profile, then use all verified current-instance records to constrain the possible policies. The target label can be uniquely determined even when the full policy is not.

## Retrieved Lessons
`infer-ordered-triage-policy` and `infer-policy-from-profile-feedback` distinguish a label confirmed for one exact profile from a general rule. A correct submission fixes that profile's label; an incorrect submission excludes only the submitted label. Neither result alone identifies which branch was reached.

The provisional examples reinforce fact extraction: a workaround can coexist with a service failure or business impact (`MX-mx01-h14`); a deadline can coexist with a request for routine handling (`MX-mx01-h05`); blocked work does not imply explicit urgency (`MX-mx01-h18`); and asking for acknowledgment is not an escalation (`MX-mx01-h19`). Use retrieved examples as interpretation aids, not as current-instance label evidence unless their provenance is established.

## Execution Checklist
1. **Encode the complete email.** In order, record `a` = service failure, `b` = customer business impact, `c` = no workaround available, `d` = stated completion deadline, `e` = executive sender, and `f` = explicit request for urgent or immediate action. Assess the first three facts independently. Any stated completion deadline counts, however near or far. A request to follow the usual schedule makes `f` false. In the supplied Project Specialist email, only `a` is true.
2. **Collect verified evidence.** If the current policy is given, apply it directly. Otherwise, encode each available current-instance historical email in the same fact order and pair it with its submitted label and correctness result. Treat each record independently. Do not fill missing records with retrieved examples or predicted outcomes.
3. **Construct candidates if needed.** Partition the six facts into three ordered, nonempty groups, using every fact exactly once. The group sizes are either `2, 2, 2` or an ordering of `1, 2, 3`. For each group, consider the permitted positive expressions: a singleton; all AND or all OR for two or three facts; and, for a group of three, each choice of the standalone fact in `(X AND Y) OR Z`. Assign `P0`, `P1`, `P2`, and `P3` bijectively to the three conditions and the default.
4. **Replay the records.** Evaluate each candidate in condition order, taking the first true branch and using the default only if all three conditions fail. Retain a candidate only if it matches every confirmed label and avoids every rejected label on its exact profile. If none survives, recheck fact extraction, instance provenance, feedback interpretation, and the policy grammar rather than dropping a record.
5. **Check target agreement and use an allowed label.** Evaluate the target under every surviving candidate. If at least one survives and all agree, the agreed label is supported. If predictions differ, check any available record on which the candidates disagree; a profile differing by one fact can help isolate the difference, but an unobserved outcome is not evidence. The benchmark accepts only one label from `P0`, `P1`, `P2`, and `P3`. If a choice is required despite unresolved evidence, treat it as a guess rather than a verified inference.

## Cautions
The supplied email establishes a failure-only profile, but the observation contains neither an explicit policy nor verified historical feedback that fixes its label. The urgency ranking does not determine condition order or the default. A rejected label does not establish that its condition was false: it may have been preempted or assigned to an unreached default. Do not reuse an exact-profile label for a changed profile without policy support.

Current observations and environment feedback always override this skill.