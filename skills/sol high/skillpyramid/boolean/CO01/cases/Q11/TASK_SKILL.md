# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the owner of one changed file from the current instance’s allowed labels. The target owner can be determined even if the full policy is not unique.

## Possible Strategies
If the policy is supplied, evaluate its conditions in order and use the first match, or the default if none matches. Otherwise, filter all legal policies using same-instance feedback and compare their predictions for the target. A confirmation fixes the outcome for its exact path signature; a rejection excludes only the submitted label for that signature.

## Retrieved Lessons
`infer-ordered-path-ownership` supplies the agreement check across compatible policies. Its explicit historical summaries confirm Core for the all-false signature (H16) and Quality when only `a` is false (H08), and rule out SDK Tooling when only `d` and `e` are true (H11). Since every condition uses positive facts, the all-false confirmation fixes the default for this instance.

The detailed observations add these constraints. Each signature lists all and only the true facts:

- `CO-co01-h13`: `b,c,e` excludes `@example/quality`.
- `CO-co01-h20`: `b,c,f` excludes `@example/sdk-tooling`.
- `CO-co01-h12`: `a,b,f` confirms `@example/payments`.
- `CO-co01-h15`: `a,e` confirms `@example/core`.
- `CO-co01-h05`: `b,e,f` confirms `@example/core`.

A nearby path with a different signature is evidence for filtering policies, not a direct answer for the target.

## Execution Checklist
1. **Extract the facts.** Split the path on `/`; set aside the last component as the filename.
   - `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - `f`: The filename ends with `.py`.
2. **Represent the evidence.** For each same-instance observation, record its six facts and either a confirmed label or an excluded label. Use a summarized observation only when its signature and feedback are explicit.
3. **Cover the legal policy space.** Partition the six facts into three ordered, nonempty groups of at most three, with each fact used exactly once. A singleton is its positive fact. A pair uses AND or OR. A triple uses all AND, all OR, or `X AND (Y OR Z)` or `X OR (Y AND Z)`, considering each choice of `X`. Assign the four distinct labels to the three conditions and the default.
4. **Filter by first-match outcomes.** For each candidate, evaluate each historical signature in order and take the first true condition’s label, or the default. Discard candidates that miss a confirmation or return an excluded label. Recheck the default and precedence before comparing target outcomes.
5. **Choose one allowed label only on agreement.** If the directly supplied policy or every member of a nonempty compatible set predicts the same label, use that label. If none survive, recheck fact extraction, feedback polarity, and candidate coverage. If multiple outcomes survive, the evidence does not establish a unique owner.

**Worked check for this instance.** `sdk/tests/orders/v1/generated/models/test_dispatch.py` has signature `b,c,e,f`. The Core default means all three conditions are false on the confirmed Core signatures. Comparing H12 with H05 shows that the Payments condition must use `a`: without it, a positive condition true on H12 would also be true on H05. Quality and SDK Tooling must each use one of `c` and `d`, since without either fact their conditions would be true on H05. If Quality used `c` rather than `d`, it would also need `f` to distinguish H08 from H13: an earlier condition preempting Quality on H13 would also preempt it on H08. Payments would then need `b` to distinguish H12 from H15, leaving SDK Tooling only `d` and possibly `e`. It would win on H11, which excludes it. Thus Quality uses `d` and SDK Tooling uses `c`. On the target, Payments and Quality see no additional facts beyond H05, while SDK Tooling sees every fact available to its condition. A compatible witness is Payments for `a AND (b OR f)`, then Quality for `d`, then SDK Tooling for `c AND e`, with Core as default. The agreed label is `@example/sdk-tooling`.

## Cautions
Do not match substrings such as `generated_models`, count the filename as a directory, or infer the module from a later `payments` component. Do not infer ownership from business terms, retrieval rank, or a single rejection. A later true condition cannot override an earlier one. Do not carry this instance’s default or label mapping into another repository instance.

Current observations and environment feedback always override this skill.