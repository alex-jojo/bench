---
name: CO-co09-h17
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Rule:**  
If the path starts with `sdk/tests/`, assign to `@example/sdk-tooling`. This takes precedence over other conditions (e.g., presence of `generated`, `v2`, or `models` directories).  

**Evidence:**  
- **Trajectory H17** confirms this rule: the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` starts with `sdk/tests/`, and the correct label was `@example/sdk-tooling`.  
- Other conditions (e.g., `generated` and `v2` directories) are present but irrelevant here due to the ordered evaluation of conditions.  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., whether `generated` or `v2` could override this rule in other cases) is not tested here.  
- No evidence rules out that `sdk/tests/` paths could map to other labels in different contexts.  

**Future Guidance:**  
Prioritize paths starting with `sdk/tests/` for `@example/sdk-tooling`. For other paths, evaluate deeper directory components (e.g., `generated`, `v2`, `models`) in the order of the defined conditions.
