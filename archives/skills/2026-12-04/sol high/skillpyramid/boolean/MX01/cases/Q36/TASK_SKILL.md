# Infer Email Triage Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one of P0, P1, P2, or P3 for a complete email. Separate the facts stated in the email from the policy that maps those facts to a priority.

## Possible Strategies
If the current policy is given, evaluate its conditions in order and take the first true condition’s label. Use the default only if all three conditions are false.

If the policy is unknown or incomplete, check feedback for the target’s exact six-fact profile first. Then filter the legal policies against all applicable feedback. The target can have a unique label even when several policies remain possible.

## Retrieved Lessons
- **Infer an Ordered Triage Policy:** Test complete policies, including condition order and default, against every feedback record. Since the conditions use disjoint positive facts, each false condition needs a different false fact. With fewer than three false facts, the default cannot win. This does not tell you which priority is the default.
- **Infer a Triage Policy from Profile Feedback:** Correct feedback fixes a label for an exact profile. Incorrect feedback excludes only the submitted label for that profile. A rejected label’s condition could be false, preempted by an earlier condition, or the default that was not reached. Compare surviving predictions for the target rather than insisting on a unique policy.
- **Exact-profile examples:** Use these constraints only if the records are known to belong to the current policy. In each example, unlisted facts are false: H17 confirms P1 for `b,c,e,f`; H05 confirms P2 for `c,d,e`; H06 excludes P1 for `c,d,f`; H18 excludes P2 for `a,b,c`. None establishes a label for a changed profile.

## Execution Checklist
1. **Encode the complete email.** Read the sender role, subject, and body. Set `a` for a reported service failure, `b` for customer business impact, `c` for no available workaround, `d` for any stated completion deadline, `e` for an executive sender, and `f` for an explicit request for urgent or immediate action. A request to follow the usual schedule makes `f` false. Assess `a`, `b`, and `c` independently: normal service can coexist with blocked customer work and no workaround.
2. **Identify the applicable evidence.** Use the explicit current policy if available. Otherwise encode each same-instance historical email in the same fact order. For each profile, start with all four labels, intersect with the submitted label on correct feedback, and remove only the submitted label on incorrect feedback. Combine constraints only for identical profiles. A reference to a record without its submitted label and result adds no constraint.
3. **Generate and test candidate policies when needed.** Partition the six facts into three ordered, nonempty groups of at most three facts, using each fact exactly once. For a singleton use the fact itself; for a pair try AND and OR; for a triple try all-AND, all-OR, and `(X AND Y) OR Z` with each choice of the standalone fact `Z`. Try every assignment of the four distinct labels to the three positions and the default, respecting any known policy details. Replay each record by first-match evaluation and discard candidates whose prediction violates any constraint.
4. **Verify the target and choose a label.** With at least one surviving policy, collect their first-match labels for the target. If they agree, use that label. If they disagree, recheck the fact encoding and look for existing same-instance evidence that distinguishes the candidates. An unobserved comparison is not evidence. If the interface still requires a choice, choose only among the remaining labels and treat the choice as uncertain. If no policy survives, recheck the facts, feedback scope, grammar, and rule order before treating the evidence as inconsistent. The classification value is one of P0, P1, P2, or P3.

## Cautions
Do not infer condition order from priority rank or assign priority by intuitive severity. A deadline counts regardless of proximity, but even a near deadline does not make a request urgent. For example, normal service, blocked work, no workaround, a stated deadline, a specialist sender, and an explicit immediate-action request give `a=false, b=true, c=true, d=true, e=false, f=true`. That profile cannot reach the default, but the profile alone does not identify a priority.

Current observations and environment feedback always override this skill.