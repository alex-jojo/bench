---
name: infer-ordered-path-ownership
description: |
  Combine exact path observations to infer ownership only when every compatible ordered rule list agrees.
---

# Infer Ordered Path Ownership

## Purpose
Combine evidence from lower-level skills to constrain an ordered ownership policy. Treat confirmations and exclusions as evidence about exact path signatures, not as general ownership rules.

## When to Use
Use when classifying a changed file from its path using confirmed and rejected ownership submissions from the same repository instance.

## Inputs / Expected Context
- The changed path and the historical observations represented by the referenced skills.
- Four allowed owners: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, and `@example/core`.
- Three ordered conditions and one default, each mapped to a different owner. Each of the six facts appears exactly once across the three conditions. The permitted forms are a single positive fact, two or three facts joined by AND or OR, `X AND (Y OR Z)`, and `X OR (Y AND Z)`.

## Workflow

1. **Normalize the paths.** Split each path on `/` and separate the filename from the directories. Record six Boolean facts:
   - `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - `f`: The filename ends in `.py`.

2. **Apply the fallback constraint and exact-signature confirmations.** Use the fallback constraint to restrict candidate policies. For each remaining confirmation, require the confirmed owner to win on the recorded signature.

   [reuse skill: CO-co01-h16 | when: applying the all-false observation | provides: Core as the confirmed default]

   [reuse skill: CO-co01-h02 | when: applying the non-Python generated Payments source observation | provides: a Core confirmation]

   [reuse skill: CO-co01-h05 | when: applying the Python test models observation | provides: a Core confirmation]

   [reuse skill: CO-co01-h06 | when: applying the v2 test observation | provides: a Quality confirmation]

   [reuse skill: CO-co01-h07 | when: applying the v2 Python Payments test observation | provides: a Payments confirmation and a required condition match]

   [reuse skill: CO-co01-h08 | when: applying the test observation with only the Payments fact absent | provides: a Quality confirmation and a first-or-second position bound]

   [reuse skill: CO-co01-h09 | when: applying the generated v2 test observation | provides: a Quality confirmation]

   [reuse skill: CO-co01-h10 | when: applying the generated Python source observation | provides: a Core confirmation]

   [reuse skill: CO-co01-h12 | when: applying the Python Payments test observation without special directories | provides: a Payments confirmation]

   [reuse skill: CO-co01-h15 | when: applying the non-Python Payments source models observation | provides: a Core confirmation]

3. **Apply the exclusions independently.** A rejection rules out only the submitted owner for the recorded signature; it does not confirm any other owner.

   [reuse skill: CO-co01-h01 | when: applying the Python generated Payments source observation | provides: a Core exclusion and a required condition match]

   [reuse skill: CO-co01-h03 | when: applying the non-Python generated Payments test observation | provides: a Core exclusion and a required condition match]

   [reuse skill: CO-co01-h04 | when: applying the generated v2 source models observation | provides: a Core exclusion]

   [reuse skill: CO-co01-h11 | when: applying the observation with only v2 and models present | provides: an SDK Tooling exclusion]

   [reuse skill: CO-co01-h13 | when: applying the generated test models observation without v2 | provides: a Quality exclusion]

   [reuse skill: CO-co01-h14 | when: applying the generated Python Payments source observation without v2 | provides: a Quality exclusion]

   [reuse skill: CO-co01-h17 | when: applying the non-Python generated v2 test models observation | provides: a Payments exclusion and a required condition match]

   [reuse skill: CO-co01-h18 | when: applying the Python v2 Payments source observation | provides: an SDK Tooling exclusion]

   [reuse skill: CO-co01-h19 | when: applying the tests-only observation | provides: a Payments exclusion]

   [reuse skill: CO-co01-h20 | when: applying the generated Python test observation without v2 or models | provides: an SDK Tooling exclusion]

4. **Retain only compatible policies.** Consider every rule list permitted by the fact, syntax, and label constraints. For each observation, take the owner of the first true condition, or the default if none is true. Keep a list only if it satisfies the fallback constraint, all confirmations, and all exclusions. Contrasts such as H01 and H02 constrain how the result changes when one fact flips, but do not by themselves identify a full condition or its priority.

5. **Classify the new signature by agreement.** Evaluate it against every surviving list. Assign an owner only if at least one list survives and all surviving lists return the same owner. If they disagree, leave ownership unresolved. If none survive, recheck the signatures, feedback, and rule constraints.

## Verification
Check exact directory boundaries and the filename suffix before evaluating any rules. Confirm that each retained list honors the fallback constraint supplied in step 2 and that a later match never overrides an earlier one. Because the conditions use disjoint positive facts, each false condition needs a different absent fact: with only two absent facts, the default is unreachable; with only one absent fact, the winner must be first or second. Recheck every retained list against all historical observations before testing agreement on the new path.

## Constraints / Guardrails
Do not infer module ownership from the filename, the file’s business purpose, or a later `payments` directory. Do not extend an exclusion or confirmation to a changed signature without evaluating the compatible policies. Do not assume a condition was false merely because its owner did not win; an earlier match may have taken precedence. Do not select one plausible policy when other compatible policies remain.

## Output
One allowed owner when all compatible policies agree. Otherwise, report unresolved ownership and distinguish disagreement among compatible policies from inconsistent evidence that leaves no compatible policy.
