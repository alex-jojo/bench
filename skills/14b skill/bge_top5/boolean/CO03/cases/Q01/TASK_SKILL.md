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

<trajectory_skill id="H16">


**Skill Induction:**  
When a file path contains `generated` or `v2` and ends with `.py`, the label `@example/payments` is assigned, even if the immediate directory after `sdk/src/` is not `payments`. This suggests that the presence of `generated` or `v2` in the path, combined with a `.py` extension, overrides the default team assignment rules for this instance. However, this contradicts the stated condition `a` (which requires `payments` as the immediate directory after `sdk/src/`), indicating a possible exception or misalignment in the rule application. Further data is needed to confirm whether this is a general rule or an isolated case.  

**Supporting Trajectory ID:** H16  
**Unresolved Alternatives:** The correct team for paths with `generated`/`v2` and `.py` extensions may depend on other unobserved factors, such as the file's business purpose or deeper directory structure, which are explicitly ignored in the rules.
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