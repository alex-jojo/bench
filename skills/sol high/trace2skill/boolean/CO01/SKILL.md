---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/`; the last component is the filename. Set `a` only if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Ignore deeper `payments` directories, the filename, and the file's purpose for this check. Set `b` independently from the `sdk/tests/` prefix. Set `c`, `d`, and `e` by matching the exact directory components `generated`, `v2`, and `models`, respectively, at any depth. Set `f` only if the filename ends with `.py`. These facts do not assign teams.
2. Evaluate the current instance's three conditions in order and use the team mapped to the first true condition. Use the default only if no condition matches. If all six facts are false, go straight to the default.
3. If the rules or mappings are unknown, retain every permitted candidate: three ordered conditions using each fact exactly once, with distinct teams for the three conditions and the default. A candidate must predict the submitted team on each correct observation and a different team on each incorrect observation. Use incomplete records only for what they establish; do not invent paths, fact values, or matching conditions. The target owner is established only if at least one candidate remains and all remaining candidates agree on that path. Otherwise, recheck the facts and seek more evidence when possible.
4. Submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

Record each observation's full repository-relative path, exact submitted team, and terminal feedback together when available. Correct feedback confirms the team for that observation, not for similar paths. Incorrect feedback excludes only the submitted team for that observation; it does not identify the owner or diagnose the mistake. Do not create an exact-path lookup entry when the full path is missing.

### Confirmations and parsing checks
- H02 confirmed `@example/core` for a file under `sdk/src/payments/`. H05 confirmed `@example/core` and H07 confirmed `@example/payments` for files under `sdk/tests/`. The summaries omit the full paths and do not establish which conditions matched. Neither prefix determines the owner.
- H12 illustrates that `sdk/tests/payments/` sets both `a` and `b` regardless of the filename; it does not establish an owner for payments tests.
- H16 confirmed `@example/core` with all six facts false. This establishes the default for this instance, not a conditional route.

### Path-specific exclusions
Only the listed facts are true for each path. The owner was not confirmed.
- H01: `sdk/src/payments/v2/generated/codecs/refund_codec.py` — `a`, `c`, `d`, `f`; excludes `@example/core`.
- H03: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` — `a`, `b`, `c`, `d`; excludes `@example/core`.
- H04: `sdk/src/orders/v2/generated/models/dispatch.ts` — `c`, `d`, `e`; excludes `@example/core`.
- H11: `sdk/src/orders/v2/custom/models/dispatch.ts` — `d`, `e`; excludes `@example/sdk-tooling`.
- H13: `sdk/tests/orders/v1/generated/models/dispatch.test.ts` — `b`, `c`, `e`; excludes `@example/quality`.
- H14: `sdk/src/payments/v1/generated/codecs/refund_codec.py` — `a`, `c`, `f`; excludes `@example/quality`.
- H17: `sdk/tests/orders/v2/generated/models/dispatch.test.ts` — `b`, `c`, `d`, `e`; excludes `@example/payments`.
- H18: `sdk/src/payments/v2/custom/codecs/refund_codec.py` — `a`, `d`, `f`; excludes `@example/sdk-tooling`.
- H19: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` — `b` only; excludes `@example/payments`. Only the condition containing `b` can match; if it is false, use the default.
- H20: `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` — `b`, `c`, `f`; excludes `@example/sdk-tooling`.

## References
Consult a linked note when applicable to the current path.
