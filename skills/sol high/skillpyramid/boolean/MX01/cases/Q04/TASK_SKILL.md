# Infer Email Triage Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one of P0, P1, P2, or P3 for a complete email under the current organization’s policy. Resolve the target label if the evidence supports it, even if the full policy remains unknown.

## Possible Strategies
If the current policy is supplied, evaluate its conditions in order and use the label of the first true condition. Use the default only if all three are false. Otherwise, convert same-instance feedback into constraints on complete email profiles, eliminate incompatible policies, and compare the surviving predictions for the target.

## Retrieved Lessons
The ordered-policy skills distinguish a label confirmed for one profile from an explanation of which rule produced it. A rejection excludes only the submitted label for that profile. The rejected label could belong to a false condition, a true condition preempted by an earlier match, or a default that was not reached.

The retrieved cases illustrate exact-profile constraints. The lists below give all true facts; unlisted facts are false. Use these outcomes as constraints only if the cases are established as records from the current instance:
- H05: c, d, e; confirmed P2.
- H06: c, d, f; ruled out P1 only.
- H17: b, c, e, f; confirmed P1. Blocked work does not imply a service failure.
- H18: a, b, c; ruled out P2 only. A request for the usual schedule remains non-urgent even when work is blocked.

## Execution Checklist
1. Read the full email, including the sender role and final request. Encode six facts independently: **a** = service failure; **b** = customer business impact; **c** = no workaround is available; **d** = a completion deadline is stated; **e** = executive sender; **f** = explicitly requests urgent or immediate action. Any stated completion deadline counts, however far off. A request for the usual schedule makes **f** false. A verified workaround makes **c** false even if work is blocked.
2. Verify the supplied COO email as **a, b, e, f true; c, d false**. It reports a failed service and blocked work, confirms a workaround, states no completion deadline, and explicitly requests immediate action. The live observation supplies neither an explicit policy nor a feedback log; retrieval references alone are not feedback.
3. If the policy is unknown, encode each available same-instance historical email the same way. Keep a candidate only if it returns the submitted label for every confirmed record and a different label for every rejected record. Do not infer outcomes for modified profiles from a single record.
4. Build complete candidates by partitioning the six facts into three ordered, nonempty groups of at most three facts. For a singleton, use its positive fact. For a pair, consider AND and OR. For a triple, consider all-AND, all-OR, and each of the three choices of the lone OR term in `(X AND Y) OR Z`. Assign P0–P3 bijectively to the three ordered conditions and the default. For each profile, evaluate from first to third and use the default only if none matches.
5. Verify the survivors against every applicable record. If none survive, recheck the profile encodings, feedback polarity, and candidate coverage rather than dropping a record. As a cross-check, every false condition must contain a distinct false fact, so fewer than three false facts rule out the default for that profile. This rules out the default position for the COO email, not any particular priority label.
6. Collect the surviving target predictions. A single distinct label from a nonempty survivor set is supported; disagreement means the target remains unresolved. If needed, look for an existing record that differs in one fact and separates competing predictions. An unobserved comparison is not evidence. Even if all four retrieved case outcomes apply, they alone still allow all four labels for the COO email.
7. The current action space accepts one label from P0–P3. Use the supported label when determined. If one label is mandatory despite unresolved evidence, use a consistent best-effort fallback, such as the most frequent surviving prediction with a fixed tie-break, and treat it as a guess rather than a verified result.

## Cautions
P0–P3 ranks urgency but does not determine rule order or the default label. A date mentioned in the email is not necessarily a completion deadline, and urgency is not a deadline. Do not copy a label from a similar profile or infer a standalone trigger from an unchanged label in a one-fact comparison. Candidate frequency is a heuristic, not a calibrated probability.

Current observations and environment feedback always override this skill.