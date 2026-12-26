<trajectory_skill id="H01">
## Provisional ownership skill

For a Payments source `.py` file with both `v2` and `generated` directories but no `models` directory, rule out `@example/core`. **H01** establishes that exclusion for this exact fact pattern; it does not identify which of the other teams owns it.

At least one condition must fire for this pattern: only two facts are false, so at least one of the three disjoint positive conditions contains only true facts. `@example/core` could still be the default, belong to a condition that is false here, or belong to a true condition that loses to an earlier match. Do not carry the exclusion over to a different fact pattern without further evidence.
</trajectory_skill>

<trajectory_skill id="H02">
## Provisional ownership skill

Use `@example/core` for paths that match **H02**’s fact pattern: payments source files with both `v2` and `generated` directories, no `models` directory, and a filename that does not end in `.py`.

H02 rules out a top-priority rule that sends every payments path to `@example/payments`. It does not rule out a payments rule with an additional requirement or one that is overridden by an earlier match. `@example/core` could come from any of the three rule positions or from the default. If it came from a rule, that rule must be able to match without tests, `models`, or a `.py` suffix. Treat changes to any of the six facts as untested.
</trajectory_skill>

<trajectory_skill id="H03">
## Provisional ownership skill

For a path with H03’s signature—a Payments test under `v2` and `generated`, with no `models` directory and a non-Python filename—rule out `@example/core`. H03 leaves `@example/payments`, `@example/quality`, and `@example/sdk-tooling` possible; it confirms none of them.

H03 must match a condition rather than fall through to the default: only two facts are false, and making all three disjoint conditions false would require at least three. Which condition wins is unresolved. A Payments-and-tests condition could win if it comes first, or a generated-and-v2 condition could win if it comes first. Don’t infer precedence or extend the Core exclusion to other signatures without more evidence.
</trajectory_skill>

<trajectory_skill id="H04">
### Provisional ownership skill

**H04** rules out `@example/core` for the recorded profile: a non-payments source file under `v2/generated/models` with a `.ts` extension. For a new path with that same profile, exclude core, but leave the owner unresolved: any of the other three teams could still own it.

H04 does not show whether an explicit condition matched or the default applied. Core could still be the default if a condition matched, or it could be tied to a condition that was false or preempted. Use nearby cases that vary one fact at a time to test which features matter, and use overlapping matches to test priority. Do not infer a standalone rule for `v2`, `generated`, or `models` from H04.
</trajectory_skill>

<trajectory_skill id="H05">
## SDK ownership: provisional guidance

Use `@example/core` for paths with the same fact pattern as **H05**: a non-payments test path under `models`, with a `.py` filename and no `generated` or `v2` directory.

H05 rules out a non-core rule winning on that pattern, but it does not identify the winning condition. A core rule could match first (for example, a tests rule), or core could be the default if every condition requires a fact absent from H05. A later non-core rule could also match without winning. Don’t generalize to all tests, models, or Python files; paths with a different fact pattern remain untested.
</trajectory_skill>

<trajectory_skill id="H06">
## Provisional ownership skill

Use `@example/quality` for the profile confirmed by **H06**: a non-payments SDK test path with a `v2` directory, no `generated` or `models` directory, and a non-Python filename. The evidence rules out the other owners for that exact profile.

Do not generalize to all tests or all `v2` paths. H06 does not show whether test status or `v2` is sufficient alone, whether both are required, or whether `@example/quality` is the default. It also does not establish rule priority. To narrow the possibilities, look for otherwise matching observations that change only test status or only the presence of `v2`.
</trajectory_skill>

<trajectory_skill id="H07">
## Provisional ownership skill

Use `@example/payments` for paths with the same fact pattern as **H07**: Python files in the `sdk/tests/payments/` module with a `v2` directory and neither `generated` nor `models`. H07 confirms this combination, not a blanket rule for payments files or tests.

Payments must be a conditional branch, not the default. In H07 only `generated` and `models` were absent. Each false condition needs at least one absent fact, and the conditions cannot share facts, so all three conditions could not have been false.

The winning condition and its position remain unresolved. Both a payments-module condition (`a`) and a Python-test condition (`b AND f`) can explain H07, and either could occupy any of the three positions. For nearby paths, don’t assume the label carries over: adding `generated` or `models` might trigger an earlier branch, and H07 does not establish which of its present facts the winning condition requires.
</trajectory_skill>

<trajectory_skill id="H08">
## Provisional ownership skill

Use `@example/quality` for paths matching **H08**: a non-payments SDK test path with `v2`, `generated`, and `models` directories and a `.py` filename. H08 confirms that combination, not a rule that all tests or generated files belong to Quality.

Quality must be the first or second rule: with only the payments fact absent, at least two conditions are true. If Quality is second, the first rule failed because the module was not `payments`. Changing only the module to `payments` is untested: Quality could stay the owner if it is first, or lose to the earlier rule if it is second.
</trajectory_skill>

<trajectory_skill id="H09">
## Provisional ownership skill

Use `@example/quality` for paths matching **H09**: non-payments SDK tests under both `v2` and `generated`, with no `models` directory and a non-Python filename. H09 confirms this owner and rules out the other owners for that exact combination.

Do not generalize to all tests or all generated files. A tests-only rule, a `generated` AND `v2` rule, and a quality default after three nonmatching rules are all consistent with H09. The winning condition and its priority remain unresolved; changing any of the recorded facts is untested.
</trajectory_skill>

<trajectory_skill id="H10">
## Provisional ownership skill

Use `@example/core` for paths with the same facts as **H10**: a Python file in a non-payments source module, under `generated`, with neither `v2` nor `models` in the path.

H10 does not reveal whether a Core condition matched first or Core was the default. It rules out a non-Core rule **winning** on this combination, but not a later non-Core rule that was masked. Whether `generated` or `.py` alone is enough for Core remains untested; re-evaluate when either fact or any other path fact changes.
</trajectory_skill>

<trajectory_skill id="H11">
### Provisional ownership skill

**H11:** `sdk/src/orders/v2/custom/models/dispatch.ts` has `v2` and `models` as its only matching features. For that exact combination, rule out `@example/sdk-tooling`; the other three owners remain possible.

The winner could be a rule triggered by `v2`, `models`, or their combination, or it could be the default if no rule matches. A tooling rule might have failed to match or been overridden by an earlier rule. H11 does not distinguish these explanations or support ruling out tooling when other path features change.
</trajectory_skill>

<trajectory_skill id="H12">
## Provisional ownership skill

Use `@example/payments` for paths with the same fact pattern as **H12**: Python files under `sdk/tests/payments/` with no `generated`, `v2`, or `models` directory. The confirmed example is `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`.

H12 does not establish that the payments module alone determines ownership. A module rule, a rule matching Python tests, or a payments default could all explain the result. It does rule out any ordering in which another team’s rule wins on this pattern, and any payments rule that requires one of the absent directories. For a different pattern, keep those explanations open; look for examples that change one fact at a time.
</trajectory_skill>

<trajectory_skill id="H13">
### Ownership: generated test models

**H13** rules out `@example/quality` for `sdk/tests/orders/v1/generated/models/dispatch.test.ts`: a non-payments test with both `generated` and `models` directories, no `v2` directory, and a non-Python filename. Don’t assign Quality from the test prefix alone.

The actual owner is unconfirmed. A Quality condition might not match or might be overridden by an earlier condition; Quality could also be the default that a matching condition bypasses. Treat similar paths as unresolved unless more evidence identifies the winning rule.
</trajectory_skill>

<trajectory_skill id="H14">
### Provisional ownership skill

For a Payments source `.py` file under `generated` with no `v2` or `models` directory, rule out `@example/quality` when the same path facts recur (H14). Do not assign `@example/payments` solely from the module name: Payments, SDK Tooling, and Core all remain possible for this pattern.

H14 does not tell us whether another condition matched first or the default applied. It also leaves Quality untested on other patterns, including tests, `v2`, and `models` paths.
</trajectory_skill>

<trajectory_skill id="H15">
## Ownership skill: Payments source models

Use `@example/core` for paths with the same profile as **H15** (`sdk/src/payments/v1/custom/models/refund.ts`): payments-module source files under `models`, with no `generated` or `v2` directory and no `.py` suffix. H15 confirms Core for that exact profile, not for all payments or model files.

H15 leaves two explanations open: Core was the first matching condition, or no condition matched and Core was the default. It rules out any rule set that selects another team for this profile, but not a non-Core condition that matches later. When a path differs from H15, don’t assume the changed feature is either decisive or irrelevant.
</trajectory_skill>

<trajectory_skill id="H16">
## Ownership skill: confirmed fallback

Use `@example/core` when none of the ownership conditions match. In H16, `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` had all six facts false, so its confirmed `@example/core` label identifies the default and rules out `@example/core` as the owner of any matching condition.

H16 does not reveal what triggers the other owners or which condition takes precedence. A path with some facts true may still fall through to `@example/core` if no full condition matches; H16 neither confirms nor rules out that outcome for any such path.
</trajectory_skill>

<trajectory_skill id="H17">
## Provisional ownership skill

For a non-Python file in the `orders` test module with `v2`, `generated`, and `models` directories, rule out `@example/payments` (H17). The default branch cannot decide this case: only two facts are false, so at least one of the three conditions contains only true facts and must match. The winning team is still unknown.

Do not generalize this to all tests or generated files. Payments could be the default, belong to a condition that was false here, or belong to a true condition that lost to an earlier match. Use contrasting paths that vary one feature at a time to distinguish these possibilities.
</trajectory_skill>

<trajectory_skill id="H18">
## Provisional ownership skill

For a Python file in the `payments` source module under `v2`, with neither a `generated` nor a `models` directory, rule out `@example/sdk-tooling` for that exact profile (H18). The owner is still unknown: a different condition may have matched first, or the default may have applied.

Do not extend this exclusion to other payments or `v2` files. In particular, test paths, generated paths, and model paths remain untested.
</trajectory_skill>

<trajectory_skill id="H19">
## Provisional ownership skill

**H19** rules out `@example/payments` for `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` and paths with the same fact pattern: only the tests fact is true. The actual owner is still unknown.

Keep two explanations open: if the tests fact alone triggers its condition, that condition’s owner is not Payments. If it needs another fact, the default was used and is not Payments. H19 does not distinguish these cases or rule out Payments for test paths with additional matching facts.
</trajectory_skill>

<trajectory_skill id="H20">
## Ownership skill: generated order tests

Use **H20** as a negative anchor. It rules out `@example/sdk-tooling` for `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` and paths with the same pattern of facts: a generated Python test outside the payments module, with neither a `v2` nor a `models` directory. The correct owner is still unknown.

Don’t use `generated` as an automatic tooling override, or infer that generated files never belong to tooling. In H20, a tooling condition could have failed an additional requirement or been preempted by an earlier condition. A non-tooling default is also possible. The observation does not distinguish these explanations.
</trajectory_skill>