# Infer Ordered Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one allowed priority for a complete email under the current organization's first-match policy. Keep a supported classification separate from a required choice made under uncertainty.

## Possible Strategies
- **Explicit policy:** Extract the six facts, evaluate the three conditions in policy order, and use the label of the first true condition. Use the default only if all three conditions are false.
- **Incomplete or hidden policy:** Use verified same-policy feedback to filter legal candidate policies. The target label is established if at least one candidate survives and all survivors predict the same label. The full policy need not be uniquely identified.

## Retrieved Lessons
The policy-inference skills distinguish evidence about an exact six-fact profile from evidence about which condition fired. Correct feedback requires the submitted label for that profile; incorrect feedback excludes only the submitted label. Neither establishes a general trigger on its own.

Use the following retrieved calibration records only if they are verified to apply to the current policy. Unlisted facts are false:
- H17: `b, c, e, f` → confirmed P1. Blocked work can coexist with normal service.
- H05: `c, d, e` → confirmed P2. A completion deadline can coexist with a request for routine handling.
- H06: `c, d, f` → P1 excluded. The record does not confirm an alternative.
- H18: `a, b, c` → P2 excluded. Blocked work does not make routine handling an urgent request.

## Execution Checklist
1. Read the complete email, including the sender role and request. Record the six facts independently:
   - `a`: The email reports a service failure.
   - `b`: The customer's business is affected.
   - `c`: No workaround is available. An available workaround makes `c` false, even if work is blocked.
   - `d`: The email states a completion deadline. Any stated deadline counts, however near or far.
   - `e`: The sender is an executive.
   - `f`: The sender explicitly requests urgent or immediate action. A request to follow the usual schedule makes `f` false, even if work is blocked or the deadline is near.
2. Check for an explicit current policy. If it is missing or incomplete, encode each verified historical email separately and pair its profile with the submitted label and correctness feedback. A retrieved profile description without its submitted label is not a usable constraint.
3. To enumerate candidates, partition `a` through `f` into three ordered groups of one to three facts, using each fact exactly once. For each group, consider only the allowed forms: a single positive fact, a two- or three-fact AND or OR, or `(X AND Y) OR Z` with each possible singleton `Z` for a three-fact group. Assign the four different labels to the three positions and the default in every permissible arrangement. Retain only candidates that honor the stated policy details, reproduce every confirmed label, and avoid every excluded label under first-match evaluation.
4. Evaluate the target under every survivor. If none survive, recheck fact polarity, record provenance, feedback interpretation, and policy syntax. If predictions disagree, look for existing same-policy evidence on a profile where the candidates differ; a comparison that changes just one fact can help isolate the disagreement. A predicted outcome is not feedback.
5. Supply exactly one allowed label: P0, P1, P2, or P3. Use the established label when available. If a choice is mandatory and several labels remain possible, choose only from that set and treat the choice as unverified.

## Cautions
Priority rank does not determine condition order or the default label. A rejected label might correspond to a false condition, a true condition preempted by an earlier match, or an unreached default. Do not transfer a label from a similar profile without policy support.

A false condition must contain at least one false fact. Since the conditions use disjoint facts, fewer than three false facts rules out the default; it does not identify the winning label. In the supplied email, `b, d, e, f` are true and `a, c` are false. The default is therefore unreachable, but the profile alone does not establish a priority.

Current observations and environment feedback always override this skill.