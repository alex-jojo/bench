# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one changed file using the benchmark’s path facts and first-match ownership policy. Establish a label only when the evidence supports the same prediction across all compatible policies; the policy itself need not be uniquely determined.

## Possible Strategies
If the current policy is explicitly given, evaluate its conditions in order and use the first match. Otherwise, translate the target and historical paths into Boolean signatures, use feedback to eliminate incompatible policies, and compare the surviving predictions for the target.

## Retrieved Lessons
The retrieved `infer-ordered-path-ownership` workflow tests agreement across compatible policies rather than choosing the rule that looks most plausible. An all-false signature can identify the default: all permitted conditions use positive facts and are false on that signature. The retrieved H16 summary confirms `@example/core` as the default for this instance, not for other instances.

The direct observations below describe exact signatures: facts not listed are false. They are evidence for this instance only.

- `CO-co01-h15`: `a,e` confirms `@example/core`.
- `CO-co01-h05`: `b,e,f` confirms `@example/core`.
- `CO-co01-h12`: `a,b,f` confirms `@example/payments`.
- `CO-co01-h13`: `b,c,e` excludes `@example/quality`.
- `CO-co01-h03`: `a,b,c,d` excludes `@example/core`.

A confirmation establishes the winning label, not which other conditions also match. A rejection excludes only the submitted label for that signature. When a retrieved summary leaves a fact unspecified, do not silently set it to false.

## Execution Checklist
1. **Extract the six facts.** Split the path on `/` and set aside its last component as the filename.
   - `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: A directory component anywhere in the path is exactly `generated`, `v2`, or `models`, respectively.
   - `f`: The filename ends in `.py`.

   As a parsing check, `sdk/tests/payments/v2/custom/models/refund.test.ts` has `a,b,d,e` true and `c,f` false.

2. **Record feedback by signature.** For each exact historical signature, start with the four allowed labels. Intersect that set with each confirmed label and remove each rejected label. Apply observations only to the instance they came from. If a summary is incomplete, use the original observation when supplied; otherwise, retain the unknown facts rather than committing to an exact signature.

3. **Construct the candidate policies.** Partition the six facts into three ordered, nonempty groups of at most three facts, using each fact exactly once. The group sizes are either `2,2,2` or a permutation of `1,2,3`. A one-fact group uses that fact alone; a two-fact group uses AND or OR. A three-fact group uses all AND, all OR, or either mixed form `X AND (Y OR Z)` and `X OR (Y AND Z)`, considering each fact as `X`. Assign the four distinct allowed labels to the three condition slots and the default, respecting any confirmed default.

4. **Filter by first-match predictions.** For each candidate and historical signature, take the label of the earliest true condition, or the default if none is true. Discard the candidate if its prediction violates any confirmation or exclusion. As a cross-check, each false condition needs an absent fact from its own group. With only two absent facts the default is unreachable; with only one absent fact the winner must be first or second.

5. **Check agreement on the target.** Evaluate the target the same way under each survivor. If at least one policy survives and all survivors agree, use that exact label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`. If none survive, recheck path parsing, feedback polarity, and enumeration coverage. If survivors disagree, treat ownership as unresolved; do not present a guess as established.

## Cautions
A later directory named `payments`, the filename, and the file’s business purpose do not establish the module. Substrings such as `generated_models` do not count as either `generated` or `models`. Similar paths can receive different labels, and a later true condition cannot override an earlier match. Do not substitute generic CODEOWNERS precedence for the benchmark’s stated order.

Current observations and environment feedback always override this skill.