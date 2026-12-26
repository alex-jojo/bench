---
name: CO-co02-h04
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation**:  
When a file path contains both `generated` and `v2` directories (facts **c** and **d**), the team is **not** `@example/payments`. This is confirmed by the incorrect submission in **trajectory H04**, where the path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` (containing `v2` and `generated`) was incorrectly labeled as `@example/payments`.

**Unconfirmed Alternatives**:  
- The correct team for paths with `generated` and `v2` could be `@example/sdk-tooling` or `@example/core`, but this requires further evidence.  
- No rule has been established for paths with only `generated` or only `v2` (e.g., `sdk/src/payments/models/file.py` would require separate evaluation).

**Actionable Guidance**:  
- If a path includes **both** `generated` and `v2`, **exclude** `@example/payments` as the team.  
- Investigate other conditions (e.g., `models`, `tests`, or filename patterns) to determine the correct team in such cases.  

**Unresolved**:  
- The exact mapping for paths with `generated` and `v2` remains ambiguous without additional feedback.
