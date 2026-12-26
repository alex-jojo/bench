# Infer Email Triage Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one complete email as P0, P1, P2, or P3 under the current organization’s policy. Distinguish a verified label from a guess when multiple policies fit the evidence.

## Possible Strategies
- **Policy given:** Encode the email’s six facts and evaluate the conditions in their stated order. Use the label of the first true condition, or the default if none is true.
- **Policy hidden:** Check for confirmed feedback on the exact target profile. Otherwise, filter all legal policies against the available same-instance records. The target label can be determined even when the full policy cannot, provided at least one policy survives and all survivors agree.

## Retrieved Lessons
`infer-ordered-triage-policy` contributes first-match policy filtering and a useful position bound: reaching the second, third, or default branch requires one, two, or three false facts, respectively. Each earlier false condition needs its own false fact because the conditions do not share facts. This bound does not identify the winning label.

`infer-policy-from-profile-feedback` contributes the exact-profile check. Correct feedback fixes the label for that profile. Incorrect feedback excludes only the submitted label for that profile. A nearby profile is useful for checking a candidate policy, not for copying a label.

The supplied calibration records give the following constraints. Facts not listed in a profile are false:
- `MX-mx01-h17`: `b,c,e,f` → P1 confirmed. Blocked work can coexist with normal service.
- `MX-mx01-h06`: `c,d,f` → P1 excluded; no replacement label is confirmed.
- `MX-mx01-h05`: `c,d,e` → P2 confirmed. A completion deadline can coexist with a request for routine handling.
- `MX-mx01-h18`: `a,b,c` → P2 excluded; blocked work does not make a routine request urgent.

## Execution Checklist
1. **Read the full email and sender role.** Record six Boolean facts in this order: `a` reports a service failure; `b` the customer’s business is affected; `c` no workaround is available; `d` a completion deadline is stated; `e` the sender is an executive; `f` the sender explicitly asks for urgent or immediate action. Assess the facts independently. Any stated completion deadline counts, and a request to follow the usual schedule makes `f` false.
2. **Identify usable evidence.** Use the policy if explicitly supplied. Otherwise, encode each available same-instance record as a six-fact profile, the label submitted, and whether it was correct. Do not count references with no stated outcome as feedback.
3. **Enumerate and filter when needed.** Partition the six facts into three ordered, disjoint groups of sizes 1, 2, and 3 in any order, or 2, 2, and 2. For each group, consider the allowed expressions: a singleton, an all-AND or all-OR expression, or for a triple, each choice of singleton in `(X AND Y) OR Z`. Assign the four labels bijectively to the three conditions and the default. Replay every record by first-match evaluation. Keep a candidate only if it matches every confirmation and avoids every excluded label.
4. **Check the target predictions.** One distinct label across a nonempty set of survivors is verified. Multiple labels mean the evidence is insufficient; if additional records are already available, prioritize profiles on which the surviving policies disagree. Zero survivors means recheck fact extraction, policy syntax, instance membership, and feedback interpretation rather than silently discarding evidence.
5. **Use only a permitted label as the action value.** The action space accepts P0, P1, P2, or P3 only. It provides no abstention or probe action. If a choice is required despite unresolved evidence, treat it as a guess, not a verified result.

## Cautions
- For the supplied target, normal service makes `a` false; blocked customer work, no workaround, the November 10 completion deadline, the COO sender, and the immediate-action request make `b,c,d,e,f` true. The winner must be the first or second condition. The four calibration records alone still allow all four labels for this target; in particular, adding a deadline to H17 does not justify carrying over P1.
- Priority rank does not determine condition order or the default. A rejection does not show whether a condition was false, was preempted, or was never reached. Predictions for unobserved profiles are not new evidence.

Current observations and environment feedback always override this skill.