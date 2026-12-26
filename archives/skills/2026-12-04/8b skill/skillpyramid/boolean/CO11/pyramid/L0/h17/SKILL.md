---
name: CO-co11-h17
description: |
  The observation shows that the path `sdk/src/orders/v2/custom/models/dispatch.py` was incorrectly labeled as `@example/sdk-tooling`. The correct label must be `@example/core`, as the conditions for `@example/sdk-tooling` (directories `v2` or `models`) are met, but the feedback rules out the submitted label. This suggests that the presence of `v2` or `models` in the path maps to `@example/core`, not `@example/sdk-tooling`.
---

The observation shows that the path `sdk/src/orders/v2/custom/models/dispatch.py` was incorrectly labeled as `@example/sdk-tooling`. The correct label must be `@example/core`, as the conditions for `@example/sdk-tooling` (directories `v2` or `models`) are met, but the feedback rules out the submitted label. This suggests that the presence of `v2` or `models` in the path maps to `@example/core`, not `@example/sdk-tooling`. 

**Skill**:  
When a file path contains directories named `v2` or `models` at any depth, the team is `@example/core`. This is supported by the example where the path included both `v2` and `models`, and the correct label was determined to be `@example/core` despite the initial submission of `@example/sdk-tooling`.  

**Unresolved Alternative**:  
The mapping of `v2`/`models` to `@example/core` could also be influenced by the filename ending in `.py` (fact `f`), but the feedback explicitly rules out `@example/sdk-tooling`, leaving `@example/core` as the only viable option. Further observations are needed to confirm this pattern.
