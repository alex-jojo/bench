<trajectory_skill id="H05">


**Provisional Skill:**  
When a file path starts with `sdk/tests/` and contains a `models` directory component (regardless of depth), the owning team is **@example/sdk-tooling**, not @example/quality. This overrides the default assumption that test files in `sdk/tests/` belong to quality.  

**Evidence:**  
- Trajectory H05: The path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` includes `models` (fact e) and starts with `sdk/tests/` (fact b). The submission of @example/quality was incorrect, ruling out that label for this pattern.  
- Alternative: If `models` were absent, the default might apply, but its presence here triggers the `sdk-tooling` rule.  

**Unresolved Alternatives:**  
- Whether other combinations of `generated` (c) or `v2` (d) with `sdk/tests/` also map to `sdk-tooling` remains untested.  
- The role of file extensions (e.g., `.test.ts` vs. `.py`) in determining labels is not yet clarified.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Path Interpretation**  
If the path contains a `models` directory component (fact e) **and** the filename does not end with `.py` (¬f), assign `@example/quality`. This is supported by observation H12, where `sdk/src/orders/v1/custom/models/dispatch.ts` (e=true, f=false) was correctly labeled `@example/quality`.  

**Unresolved Alternatives**  
- The rule for `models` directories may vary for `.py` files (e.g., `@example/core` for `.py` files in `models`).  
- Other conditions (e.g., `sdk/tests/` paths or `generated`/`v2` directories) remain untested in this instance.  

**Instance-Specific Guidance**  
Prioritize checking for `models` in the path and `.py` in the filename. If both are present, default to `@example/core`; if only `models` is present, use `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by trajectory H15, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled `@example/quality`. Other conditions (e.g., presence of `v2` or `generated`) are not evaluated here, as the first matching condition (b) determines the label. Unresolved: Whether other paths under `sdk/tests/` might map to different teams, but this case confirms the rule.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for This Instance

**Observations from Trajectory H17:**
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` contains the directory component `models` (fact **e** is true).
- The path starts with `sdk/tests/` (fact **b** is true).
- The filename ends with `.py` (fact **f** is true).

**Condition Evaluation Order:**
1. **Condition 1:** If a directory component is `models` (**e**), assign `@example/core`.
2. **Condition 2:** If the path starts with `sdk/tests/` (**b**), assign `@example/quality`.
3. **Condition 3:** If the filename ends with `.py` (**f**), assign `@example/sdk-tooling`.

**Conclusion:**
- Fact **e** (models in the path) is true and evaluated first, overriding **b** (sdk/tests/). Thus, the correct label is **`@example/core`**, not `@example/quality`.

**Unresolved Alternatives:**
- The condition order could vary (e.g., **b** might be first in other instances). This example confirms that **e** takes precedence here but does not rule out other possibilities for different paths.

**Instance-Specific Guidance:**
- Prioritize directory components like `models` (fact **e**) over `sdk/tests/` (fact **b**) when determining ownership.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If a file path contains the directory `models` (condition e), the team is `@example/core`, not `@example/sdk-tooling`. This overrides the presence of `.py` (condition f) and other factors.  

**Observations from H18:**  
- Path: `sdk/src/orders/v1/custom/models/dispatch.py`  
- `models` is present (e = true), triggering the third condition.  
- The submitted `@example/sdk-tooling` was incorrect because the presence of `models` maps to `@example/core`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `v2` or `generated`), but `models` is explicitly present.  
- The default `@example/sdk-tooling` only applies if none of the conditions are met.  

**Instance-Specific Guidance:**  
Prioritize directory components (`models`, `v2`, `generated`) over filename extensions (`.py`) when determining ownership.
</trajectory_skill>