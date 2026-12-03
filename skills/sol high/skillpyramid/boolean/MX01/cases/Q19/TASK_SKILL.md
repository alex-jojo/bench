# Infer an Email Triage Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Choose the priority for one complete email under a first-match policy. Distinguish a determined priority from a guess required by a label-only interface.

## Possible Strategies

If the current policy is supplied, evaluate its conditions in order: use the first true condition’s label, or the default if none is true. If the policy is hidden, check for confirmed feedback on the exact target profile, then use all applicable historical feedback to filter candidate policies. The target priority can be determined even when the full policy is not unique.

## Retrieved Lessons

`infer-ordered-triage-policy` and `infer-policy-from-profile-feedback` contribute two checks: replay each historical record against every candidate, and compare surviving candidates on the target rather than requiring them to agree on the entire policy.

The supplied calibration skills provide the following constraints when their records apply to the current instance. Only the listed facts are true in each profile:

- `MX-mx01-h06`: `c,d,f` excludes P1.
- `MX-mx01-h05`: `c,d,e` confirms P2.
- `MX-mx01-h19`: `c,d` confirms P2.
- `MX-mx01-h18`: `a,b,c` excludes P2.

These are profile-level constraints, not priority rules. A confirmed result does not identify the condition that produced it; a rejected result does not confirm any alternative.

## Execution Checklist

1. Read the complete email, including the sender role. Record the six facts independently: `a` service failure; `b` customer business impact; `c` no workaround; `d` stated completion deadline; `e` executive sender; `f` explicit request for urgent or immediate action. Any stated completion deadline counts. A request to follow the usual schedule makes `f` false, even when work is blocked or a deadline is near. A request to act immediately does not itself supply a completion deadline.
2. Keep the target separate from the historical records. For each same-instance record, pair its complete profile with its submitted label and result. Correct feedback requires that label for that profile; incorrect feedback excludes only that label. Do not turn a retrieved profile summary into feedback if it omits the submitted label or result.
3. If inferring the policy, partition the six facts into three ordered, nonempty groups of at most three facts, using each fact exactly once. For a one-fact group, use the positive fact. For two facts, consider AND and OR. For three facts, consider all-AND, all-OR, and each choice of the singleton in `(X AND Y) OR Z`. Assign P0, P1, P2, and P3 once each across the three conditions and the default, without assuming priority rank determines condition order.
4. Evaluate each candidate by first match on every historical profile. Keep it only if it matches every confirmation and avoids every exclusion. If none survive, recheck fact polarity, record applicability, feedback interpretation, and rule syntax rather than silently dropping a constraint.
5. Evaluate the target under every surviving policy. A nonempty survivor set that agrees determines the label. If survivors disagree, keep the remaining labels as possibilities and look for an applicable existing record that separates them. For the supplied COO email, only `e,f` are true; the four calibration constraints above still leave all four labels possible.
6. The interface accepts only P0, P1, P2, or P3. Provide one allowed label. If a choice is mandatory despite unresolved disagreement, treat it as a guess, not a verified classification.

## Cautions

Do not equate executive status, urgent wording, or a blocked customer with a particular priority. A true condition may be preempted by an earlier match, and P3 need not be the default. A hypothetical one-fact comparison can show where candidates disagree, but its predicted outcome is not evidence. The label-only interface does not support policy probes.

Current observations and environment feedback always override this skill.