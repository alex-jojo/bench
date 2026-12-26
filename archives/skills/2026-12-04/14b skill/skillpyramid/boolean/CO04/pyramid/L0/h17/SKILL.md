---
name: CO-co04-h17
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observations from H17:**
- The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` contains:
  - `generated` (fact **c**)
  - `v2` (fact **d**)
  - `.py` filename (fact **f**)
- The correct label was `@example/sdk-tooling`.

**Rule Established:**
If a file has a `.py` extension (fact **f**) and appears in a directory containing **any** of `generated` (c), `v2` (d), or `models` (e), it is assigned to **@example/sdk-tooling**.

**Unresolved Alternatives:**
- What if a file has `models` (e) but no `.py` extension? (Not tested)
- Does `v2` alone (without `generated` or `models`) suffice for `@example/sdk-tooling`? (Unconfirmed)

**Instance-Specific Guidance:**
- Prioritize checking for **(c OR d OR e) AND f** first. If true, assign `@example/sdk-tooling`.
- If false, check **a** (payments directory) or **b** (sdk/tests/ path) next.
- Default to `@example/core` if all conditions fail.
