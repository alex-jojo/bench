# Infer Email Priority from Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one complete email under the current organization's ordered triage policy. Determine the target label when the evidence supports it, even if the policy itself is not uniquely identified.

## Possible Strategies
Start with feedback for the target's exact six-fact profile. Then use all available same-instance records to filter valid policies. Evaluate the target under every surviving policy: agreement determines the label; disagreement identifies which labels remain possible.

If candidates disagree, look for an existing record whose profile differs from the target in one fact and for which the candidates predict different labels. A comparison without observed feedback is only a prediction.

## Retrieved Lessons
The ordered-policy and profile-feedback skills distinguish an observation's label from an explanation of which condition produced it. A correct submission fixes the label for that exact profile. An incorrect submission excludes only the submitted label: its condition may have been false or preempted, or the label may have been an unused default.

The supplied historical excerpts provide these constraints, with all unlisted facts false: H05 confirms P2 for `c,d,e`; H14 excludes P0 for `a,b,d`; H18 excludes P2 for `a,b,c`; H17 confirms P1 for `b,c,e,f`. Use these as exact-profile constraints for this instance, not as reusable label rules. Names, similarity scores, and references without outcomes do not add evidence.

## Execution Checklist
1. Read the sender role and the full email. Record each fact independently: `a` = service failure; `b` = customer business impact; `c` = no workaround available; `d` = stated deadline for completing the work; `e` = executive sender; `f` = explicit request for urgent or immediate action. Any stated completion deadline counts, however near or far. A request to follow the usual schedule makes `f` false, even if work is blocked or a deadline is near.
2. Encode each historical email the same way and attach only its observed confirmation or exclusion. For the supplied target, only `b` is true: work is blocked, but service runs normally, a workaround exists, there is no stated deadline, the sender is a Project Specialist, and follow-up is requested on the usual schedule.
3. If the current policy is supplied, apply it directly. Otherwise, consider all ordered partitions of `a`–`f` into three nonempty groups: sizes one, two, and three in any order, or two facts per group. A singleton is a positive fact. For larger groups, consider all-AND and all-OR; for triples, also consider `(X AND Y) OR Z` with each fact in turn as `Z`. Assign P0, P1, P2, and P3 bijectively to the three positions and the default.
4. For each candidate, evaluate conditions in order and take the first true condition's label. Use the default only if all three are false. Retain the candidate only if it matches every confirmation and avoids every exclusion. As a cross-check, three false conditions require at least three false facts because the conditions are disjoint and positive.
5. Evaluate the target under every retained candidate. If at least one survives and all predict the same priority, use that allowed label. If none survive, recheck fact extraction, record provenance, feedback polarity, syntax, and precedence. If survivors disagree, keep the possible labels distinct from a verified answer. With only the four supplied historical constraints, all four labels remain possible for the target.

## Cautions
Do not infer service failure from blocked work, or lack of a workaround from business impact. Do not infer urgency from a deadline or condition order from the P0–P3 ranking. Do not extrapolate an exact-profile result to a changed profile. The action space accepts only P0, P1, P2, or P3; uncertainty is not an additional label, and a forced choice under unresolved ambiguity is a guess.

Current observations and environment feedback always override this skill.