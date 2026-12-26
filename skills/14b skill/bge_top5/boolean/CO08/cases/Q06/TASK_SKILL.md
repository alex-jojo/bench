<trajectory_skill id="H02">


**Skill:**  
If the file's path contains the directory `models` (condition **e**), assign it to `@example/sdk-tooling`.  

**Evidence:**  
- Trajectory **H02** confirms this rule: the path `sdk/src/orders/v1/custom/models/dispatch.ts` includes `models`, and the correct label was `@example/sdk-tooling`.  
- Conditions **a** (directory `payments`) and **b** (starts with `sdk/tests/`) are false here, so the evaluation falls to condition **e**.  

**Unresolved Alternatives:**  
- Other paths with `models` might map to different labels if additional conditions (e.g., `generated`, `v2`, or `payments`) override this rule.  
- No evidence yet rules out `@example/core` or `@example/quality` for `models`-containing paths.  

**Guidance:**  
Prioritize condition **e** (presence of `models`) when evaluating paths, defaulting to `@example/sdk-tooling` unless a higher-priority condition (e.g., **a** or **b**) applies.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill:**  
If the path contains both `v2` and `models` directories (at any depth), assign to `@example/payments`. This is supported by trajectory H14, where `sdk/src/orders/v2/custom/models/dispatch.py` triggered the correct label `@example/payments` due to the presence of `v2` and `models`.  

**Unresolved Alternatives:**  
- Other combinations of `v2`/`models` with different parent directories (e.g., `sdk/src/payments/v2/models/...`) might also map to `payments`, but this has not been tested.  
- The role of `generated` or `filename ending in .py` in other conditions remains unconfirmed.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2` and `models` directories in any depth if `a` (immediate `payments` directory) and `b` (starts with `sdk/tests/`) are false.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Future Cases

**Observation:**  
When a path starts with `sdk/tests/` (condition b) and contains either `v2` (d) or `models` (e), assigning `@example/core` is incorrect.  

**Evidence:**  
- In trajectory **H15**, the path `sdk/tests/orders/v2/custom/models/test_dispatch.py` satisfies:  
  - `b` (starts with `sdk/tests/`)  
  - `d` (`v2` in the path)  
  - `e` (`models` in the path)  
  - `f` (ends with `.py`)  
- The submission of `@example/core` was marked **incorrect**, ruling out this label for paths meeting these criteria.  

**Unresolved Alternatives:**  
- The correct label could be `@example/quality` (default) or `@example/sdk-tooling` (if `generated` and `f` are also true, which they are not here).  
- No other trajectory data is available to distinguish between these options.  

**Instance-Specific Guidance:**  
Avoid `@example/core` for paths starting with `sdk/tests/` that include `v2` or `models`. Prioritize checking for `generated` (c) and `f` to evaluate `@example/sdk-tooling`, or default to `@example/quality` if no other conditions apply.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
When a file path starts with `sdk/tests/payments/` (satisfying **a**), the owning team is **@example/payments**, regardless of deeper directory components like `v2` or `generated`. The presence of `generated` or `v2` does not override this rule.  

**Observations from H18:**  
- Path: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
- **a** is true (directory after `sdk/tests/` is `payments`).  
- **b** is also true (starts with `sdk/tests/`), but **a** takes precedence in the ordered conditions.  
- The incorrect submission of `@example/core` likely stemmed from misinterpreting `generated`/`v2` as indicators of `sdk-tooling` or `core`, but **a** explicitly dictates `@example/payments`.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether **a** or **b** is evaluated first) is critical but not fully clarified by the task definition. However, **a** is explicitly tied to the module name (`payments`), making it a stronger determinant than **b** or **c/d**.  

**Future Guidance:**  
Prioritize **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) to assign `@example/payments`. Ignore deeper directories unless **a** is false.
</trajectory_skill>

<trajectory_skill id="H20">


**Provisional Skill for This Instance**  
If the path contains `generated` or `models` (conditions **c** or **e**), assign to `@example/quality`. Otherwise, if the path starts with `sdk/src/payments/` (condition **a**) **and** ends with `.py` (condition **f**), assign to `@example/payments`. If the path starts with `sdk/tests/` (condition **b**) or contains `v2` (condition **d**), assign to `@example/sdk-tooling`. Default to `@example/core`.  

**Evidence**  
- Trajectory **H20** confirms that paths with `generated` (condition **c**) map to `@example/quality`, even if they also satisfy **a** (e.g., `sdk/src/payments/...`).  
- The presence of **c** or **e** takes precedence over **a** and **f** in this instance.  
- **a** and **f** together (e.g., a `.py` file in `sdk/src/payments/`) would map to `@example/payments`, but **c**/**e** override this.  

**Unresolved Alternatives**  
- It is unclear whether **d** (v2) or **b** (sdk/tests/) would override **a** if they appeared in a path without **c** or **e**.  
- The role of **f** (`.py` files) remains untested in this instance.
</trajectory_skill>