---
name: CO-co11-h18
description: |
  The observations indicate that when a file path contains directories named `generated`, `v2`, or `models` (regardless of their position in the path), the team is consistently labeled as `@example/sdk-tooling`. This overrides other conditions like being in `payments` or `tests`. The example path includes both `v2` and `generated`, triggering the `sdk-tooling` label despite the `payments` directory. This suggests a prioritization of `generated`, `v2`, or `models` over other structural cues.
---

The observations indicate that when a file path contains directories named `generated`, `v2`, or `models` (regardless of their position in the path), the team is consistently labeled as `@example/sdk-tooling`. This overrides other conditions like being in `payments` or `tests`. The example path includes both `v2` and `generated`, triggering the `sdk-tooling` label despite the `payments` directory. This suggests a prioritization of `generated`, `v2`, or `models` over other structural cues. 

**Skill:**  
If any directory component in the path is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`. Otherwise, check if the path is in `payments` under `sdk/src` or `sdk/tests` (assign `@example/payments`), or if it starts with `sdk/tests` (assign `@example/quality`). If none apply, default to `@example/core` if the filename ends with `.py`.  

**Unresolved Alternative:**  
The presence of `v2` and `generated` might not always indicate `sdk-tooling`, but the example confirms this pattern. Future cases with similar directory components should be tested to validate consistency.
