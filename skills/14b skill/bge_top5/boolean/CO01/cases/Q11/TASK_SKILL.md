<trajectory_skill id="H04">


**Skill:**  
If a file path contains any of `generated`, `v2`, or `models` directories (at any depth), it belongs to **@example/sdk-tooling**. This overrides the default `@example/core` label.  

**Evidence from H04:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.ts`  
- Contains `v2`, `generated`, and `models` (all satisfy c, d, e).  
- Rule a (payments) and b (tests) are false.  
- The first true condition (c/d/e) maps to **@example/sdk-tooling**, not **@example/core**.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `@example/quality` or `@example/payments`) in this case, but the presence of c/d/e takes precedence.  

**Future Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` in any directory depth. Use **@example/sdk-tooling** for these cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill
**If the path starts with `sdk/tests/`, the team is `@example/core`.**

**Observations from Trajectory H05**:  
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying condition **b**.  
- No higher-priority condition (e.g., **a** or **c/d/e**) was met, so **b** determined the label.  
- The correct label `@example/core` confirms this rule.  

**Unresolved Alternatives**:  
- Could other conditions (e.g., `generated`, `v2`, `models`) override this rule? Not in this case, but untested.  
- Example: A path like `sdk/tests/generated/models/file.py` might trigger **c** and **e**, but **b** would still take precedence unless the conditions for **c/d/e** are prioritized higher (unconfirmed).  

**Instance-Specific Guidance**:  
- Prioritize **b** (paths starting with `sdk/tests/`) for `@example/core`.  
- Test edge cases where `sdk/tests/` paths also contain `generated`, `models`, or `v2` to confirm **b** remains the dominant condition.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Path-based Team Assignment Logic

**Observation:**  
The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` triggered the **default** label `@example/core`. This implies none of the three conditions were met. The path includes `generated` (fact **c**), but it lacks `v2` (fact **d**), so the condition **(c AND d)** (→ quality) is false. The path also lacks `models` (fact **e**) and ends in `.py` (fact **f**), so **(e AND f)** (→ sdk-tooling) is false. The first directory after `sdk/src/` is `orders`, not `payments` (fact **a**), and the path does not start with `sdk/tests/` (fact **b**), so **(a AND b)** (→ payments) is false.

**Provisional Rule:**  
- **Condition 1:** `a AND b` → `@example/payments`  
- **Condition 2:** `c AND d` → `@example/quality`  
- **Condition 3:** `e AND f` → `@example/sdk-tooling`  
- **Default:** `@example/core`  

**Unresolved Alternatives:**  
- The combination of `c` (generated) and `f` (.py) is not sufficient to trigger a condition, suggesting that **both** `c` and `d` (or `e` and `f`) must be true for a team label to override the default.  
- No evidence yet confirms whether `d` (v2) or `e` (models) alone would trigger a condition if paired with other facts.  

**Instance-Specific Guidance:**  
- Prioritize checking for **exact matches** of the three conditions in order. If none apply, assign the default.  
- Avoid assuming that partial matches (e.g., `c` alone) imply a team label unless explicitly required by a condition.  

**Cited Trajectory:**  
- **H10** confirms the default label is used when no conditions are met.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill:**  
If the path starts with `sdk/tests/`, assign to `@example/quality`.  

**Supporting Evidence:**  
- Trajectory H17: The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true). The incorrect submission of `@example/payments` was ruled out, implying that **b** maps to `@example/quality` instead.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm whether `sdk/tests/` paths always map to `@example/quality` or if exceptions exist.  
- The presence of `generated`, `models`, and `v2` in the path does not override condition **b** (as per the rule that earlier conditions take precedence).  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) and map them to `@example/quality` unless contradicted by explicit feedback.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for This Instance**  
If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.  

**Observations from Trajectory H19**  
- Path: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts`  
  - Starts with `sdk/tests/` (condition b is true).  
  - Not under `payments` (condition a is false).  
  - Filename ends in `.test.ts` (not `.py`, so condition f is false).  
- Submitted label `@example/payments` was incorrect, confirming that condition b maps to `@example/quality`, not `@example/payments`.  

**Unresolved Alternatives**  
- No evidence yet for how `sdk/src/` paths or other conditions (c, d, e) map to labels.  
- `@example/sdk-tooling` and `@example/core` remain untested in this instance.  

**Instance-Specific Guidance**  
For paths starting with `sdk/tests/`, default to `@example/quality`. For other paths, evaluate remaining conditions (e.g., `payments` directories, generated files, etc.) in order.
</trajectory_skill>