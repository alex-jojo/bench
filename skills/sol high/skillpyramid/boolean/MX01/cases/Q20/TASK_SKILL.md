# Infer an Email Triage Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one complete email as P0, P1, P2, or P3 using the current organization's explicit policy or the policies consistent with verified same-instance feedback.

## Possible Strategies
Use the explicit policy when supplied: evaluate its conditions in order and use the first true condition's label, or the default if none is true. If the policy is missing or incomplete, convert historical feedback into constraints on complete fact profiles. Check for an exact-profile confirmation, then compare predictions across compatible policies as needed. The target label can be determined even when the full policy is not.

## Retrieved Lessons
- **infer-ordered-triage-policy:** Filter complete policies against all feedback, including exclusions. Because conditions use disjoint sets of positive facts, each false condition requires a different false fact. With fewer than three false facts the default is unreachable; with one false fact the winner is in the first two positions. Neither bound identifies a label.
- **infer-policy-from-profile-feedback:** Correct feedback confirms the submitted label for that exact profile. Incorrect feedback rules out only the submitted label. If compatible policies disagree, look for an existing one-fact comparison on which they make different predictions. A predicted outcome is not new evidence.
- The provisional cases show why profile boundaries matter: blocked work can occur without an outage, a deadline can coexist with routine handling, and an urgent request need not produce the same label in different profiles. Use their exact-profile outcomes only if they are verified as evidence for the current instance.

## Execution Checklist
1. Read the full email and sender role. Encode facts in the order `a,b,c,d,e,f`:
   - `a`: The email reports a service failure.
   - `b`: The customer's business is affected, including when their work is blocked.
   - `c`: No workaround is available. An available workaround makes this false even if work is blocked.
   - `d`: The email states a deadline for completing the work. Any stated completion deadline counts, however near or far.
   - `e`: The sender is an executive; use the role rather than the tone or authority of the request.
   - `f`: The sender explicitly asks for urgent or immediate action. A request to follow the usual schedule makes this false, even with blocked work or a near deadline.
2. Identify what policy evidence is actually available. If the policy is explicit, apply it directly. Otherwise, encode each verified same-instance historical observation separately and record its submitted label and whether it was confirmed or excluded. An exact-profile confirmation can determine the target label if it is consistent with the rest of the evidence.
3. If inference is needed, consider ordered partitions of the six facts into three nonempty groups of at most three facts. In each group, consider only permitted expressions: a positive singleton, two or three facts joined entirely by AND or entirely by OR, or `(X AND Y) OR Z` with each possible choice of `Z`. Assign P0, P1, P2, and P3 bijectively to the three rule positions and the default. For every historical row, evaluate each candidate in order and retain it only if it matches every confirmation and avoids every excluded submission.
4. Evaluate the target under the retained policies. If at least one policy survives and all predict the same label, use that label. If none survives, recheck fact encoding, feedback polarity, expression syntax, and first-match order. If several labels remain possible, preserve that uncertainty; if a single-label submission is mandatory, any choice among them is unverified.
5. The action space accepts only P0, P1, P2, or P3 as the classification label. For the supplied Project Specialist email, the profile is `(true, true, false, true, false, true)`. The observation itself supplies no rule-to-label mapping or historical feedback, so that profile alone does not establish a priority.

## Cautions
Priority rank does not determine rule order. A rejected label may correspond to a false rule, a true rule preempted by an earlier match, or an unreached default. Do not generalize exact-profile feedback to a different profile, assume all candidates agree because one fits, or treat retrieval similarity as evidence of a label.

Current observations and environment feedback always override this skill.