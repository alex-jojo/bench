# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owner of a single changed file from its exact path. When the policy is hidden, distinguish an owner determined by the evidence from one that is merely compatible with it.

## Possible Strategies
If the current instance supplies the policy, evaluate its three conditions in order and take the first matching label, using the default only if none matches. If the policy is hidden, retain every valid ordered policy consistent with the current instance’s evidence and compare their predictions for the target path. The owner can be determined even when the full policy cannot.

## Retrieved Lessons
The retrieved `infer-ordered-path-ownership` skill treats feedback as a constraint on the winning label for an exact fact pattern, not as proof of a standalone rule. A confirmed all-false pattern identifies the default because every permitted condition is false on that pattern.

The current instance’s exact anchors illustrate the distinction. In the following patterns, unlisted facts are false:

- H12 confirms `@example/payments` for `a, b, f`; H15 confirms `@example/core` for `a, e`. Neither confirmation establishes which condition matched.
- H19 excludes `@example/payments` for `b` alone; H20 excludes `@example/sdk-tooling` for `b, c, f`; H13 excludes `@example/quality` for `b, c, e`. None identifies the actual winner.
- H16 confirms `@example/core` for the all-false pattern, fixing the default in this instance.

The current target has only `a` and `b` true. H12 differs by the Python suffix fact, and H19 differs by the payments module fact. Neither outcome transfers directly to the target. Carry these records forward only within the same instance.

## Execution Checklist
1. **Derive the path facts.** Split on `/` and treat the last component as the filename.
   - `a`: The immediate module directory after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - `f`: The filename ends with `.py`.
2. **Record usable evidence.** For each historical record with a known signature, require the submitted label if feedback is correct and forbid only that label if feedback is incorrect. Do not fill in unspecified facts from a partial description.
3. **Construct candidate policies if the policy is hidden.** Partition the six facts into three ordered, disjoint groups of one to three facts, using every fact exactly once. Use the lone fact for a singleton; try AND and OR for a pair; for a triple, try all-AND, all-OR, and both mixed forms `X AND (Y OR Z)` and `X OR (Y AND Z)`, with each fact in turn as `X`. Assign the four allowed labels bijectively to the three ordered conditions and the default, respecting any confirmed default.
4. **Filter by first-match outcomes.** For each candidate, evaluate each historical signature in order of conditions. Keep the candidate only if its winning label satisfies every confirmation and exclusion. A later match never overrides an earlier one.
5. **Verify the target result.** Evaluate the target across all surviving candidates. If at least one survives and all predict the same owner, use that allowed value for `label`: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`. If candidates disagree, the evidence does not determine a label. If none survive, recheck path parsing, feedback polarity, and policy construction before drawing a conclusion.

## Cautions
Do not count substrings, filename tokens, or later `payments` directories as module evidence. Do not treat a nearby example, a team name’s apparent business purpose, or a rejected label as proof of ownership. As a consistency check, each false condition needs a distinct absent fact because the conditions use disjoint positive facts; with fewer than three absent facts, the default is unreachable.

Current observations and environment feedback always override this skill.