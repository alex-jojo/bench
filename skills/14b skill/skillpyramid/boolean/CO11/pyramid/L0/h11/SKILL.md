---
name: CO-co11-h11
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
If a file path contains `generated` or `models` at any depth (facts `c` or `e`), the correct team is **@example/sdk-tooling**, regardless of other conditions like `b` (starting with `sdk/tests/`). The example submission of `@example/quality` was incorrect because the presence of `generated` and `models` in the path triggered the higher-priority condition for `@example/sdk-tooling`.

**Rule Established:**  
- **Condition 1:** If the path contains `generated` OR `models` (facts `c` OR `e`), assign **@example/sdk-tooling**.  
- **Condition 2:** If the path starts with `sdk/tests/` (fact `b`) and does not satisfy Condition 1, assign **@example/quality**.  
- **Condition 3:** If the path contains `v2` (fact `d`) AND ends with `.py` (fact `f`), assign **@example/core**.  
- **Default:** Assign **@example/payments** otherwise.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether `b` takes precedence over `c`/`e`) is not fully confirmed by this example alone.  
- The role of `a` (directory after `sdk/src/` or `sdk/tests/` is `payments`) remains untested in this case.  

**Citations:**  
- Example `H11` confirms that `generated` and `models` in the path override `b` (starting with `sdk/tests/`).  

**Instance-Specific Guidance:**  
Prioritize checks for `generated` or `models` first, then evaluate `sdk/tests/` or other conditions.
