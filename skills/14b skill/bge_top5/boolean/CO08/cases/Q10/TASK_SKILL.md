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

<trajectory_skill id="H11">


```markdown
**Skill:**  
If the path starts with `sdk/tests/` and contains the directory `generated` at any depth, assign to `@example/payments`.  

**Observations:**  
- Trajectory H11 confirms that paths in `sdk/tests/.../generated/...` are labeled `@example/payments`, even if the immediate directory after `sdk/tests/` is not `payments`.  
- This overrides the initial rule (a) that ties `payments` to the immediate directory after `sdk/src/` or `sdk/tests/`.  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `models`, `v2`, or `.py` files) might also influence this assignment.  
- The rule may not generalize to other directories (e.g., `sdk/src/.../generated/...`), which are not tested here.  
```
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

<trajectory_skill id="H16">


### Skill:  
**If the path starts with `sdk/tests/` (condition b) but does not end in `.py` (condition f), and contains a `models` directory (condition e), the team is `@example/sdk-tooling`.**  

**Evidence from trajectory H16:**  
- Path: `sdk/tests/orders/v1/custom/models/dispatch.test.ts`  
  - Starts with `sdk/tests/` → **condition b is true**, but filename ends in `.test.ts` (not `.py`) → **condition f is false**.  
  - Contains `models` directory → **condition e is true**.  
- Since **condition b is true**, it would normally take precedence. However, the feedback rejects `@example/quality`, implying **condition b does not map to `@example/quality`**.  
- **Condition e** (presence of `models`) likely maps to `@example/sdk-tooling`, overriding condition b when combined with other facts.  

**Unresolved alternative:**  
- If `condition b` alone maps to `@example/quality` in other cases, but the presence of `models` (condition e) changes the mapping, this introduces ambiguity. Further examples are needed to confirm whether `condition e` universally overrides `condition b` or only in specific contexts.  

**Instance-specific guidance:**  
- Prioritize **`condition e` (models)** over `condition b` when evaluating paths with test files not ending in `.py`.
</trajectory_skill>