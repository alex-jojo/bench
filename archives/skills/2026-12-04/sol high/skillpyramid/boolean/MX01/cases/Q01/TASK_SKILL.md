# Infer an Email Priority from Policy Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one of P0, P1, P2, or P3 for a complete email. Determine whether the evidence fixes the target label, even if it does not identify the full policy.

## Possible Strategies
Encode the target and historical emails as six-fact profiles. Look for exact-profile feedback first, then filter candidate policies against all available same-instance evidence. A label is determined when at least one policy survives and every survivor predicts that label for the target.

## Retrieved Lessons
- From infer-ordered-triage-policy: Correct feedback fixes the label for that exact profile; incorrect feedback excludes only the submitted label. Neither result by itself identifies the winning rule. A false condition must contain a false fact, so fewer than three false facts make the default unreachable.
- From infer-policy-from-profile-feedback: When survivors disagree, look for an existing profile that differs by one fact and on which they predict different labels. Its recorded feedback may distinguish them; an unobserved prediction is not evidence.
- The provisional records illustrate exact-profile constraints. With unlisted facts false, H05 confirms P2 for `c,d,e`; H19 confirms P2 for `c,d`; H14 excludes P0 for `a,b,d`; and H17 confirms P1 for `b,c,e,f`. Use these only when they belong to the current instance. None establishes a general trigger or default.

## Execution Checklist
1. Read the full email, including the sender role. Record `a` = service failure, `b` = customer business impact, `c` = no workaround, `d` = stated completion deadline, `e` = executive sender, and `f` = explicit request for urgent or immediate action. Check each independently. Normal service can coexist with blocked customer work, and an available workaround makes `c` false. Any stated completion deadline makes `d` true; routine follow-up or acknowledgement does not make `f` true.
2. Encode each available same-instance feedback record using the same fact order. For each profile, keep confirmed labels and excluded labels distinct. Do not infer outcomes from record IDs or descriptions that omit the submitted label or verdict.
3. Consider all ordered partitions of the six facts into three groups: sizes `2,2,2` or any ordering of `1,2,3`. For each group, consider a singleton, all-AND or all-OR for pairs and triples, and each choice of the standalone fact in `(X AND Y) OR Z` for triples. Consider all assignments of the four distinct labels to the three positions and the default. For every profile, use the first true condition, or the default when all three are false. Retain only policies consistent with every confirmation and exclusion.
4. Compare the surviving target predictions. If none survive, recheck encoding, feedback semantics, and candidate coverage. If all agree, use the agreed label. If they disagree, keep the alternatives distinct from a verified result. The action space accepts only one allowed label; if a choice is mandatory despite ambiguity, use any tie-break specified by the environment and treat the choice as unverified.

## Cautions
Priority rank does not determine condition order. Do not transfer a nearby profile’s label to the target or invent a feedback query. In the supplied example, a COO reports normal service, blocked customer work, an available workaround, a deadline, and routine follow-up: only `b,d,e` are true. The observation does not disclose the policy, and even the four retrieved constraints above leave all four labels possible for that profile.

Current observations and environment feedback always override this skill.