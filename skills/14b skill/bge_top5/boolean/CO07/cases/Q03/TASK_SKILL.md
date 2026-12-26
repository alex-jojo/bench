<trajectory_skill id="H02">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`, the correct label was `@example/quality`. This aligns with the rule that **paths starting with `sdk/tests/`** are assigned to `@example/quality`.

**Rule Established:**  
- **Condition 1:** If the path starts with `sdk/tests/` → assign to `@example/quality`.  
  (Supported by trajectory ID: `H02`)

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` in the path, or the `payments` module) were not tested in this case.  
- The default team (`@example/core`) remains untested unless no other conditions apply.

**Instance-Specific Guidance:**  
- Prioritize paths starting with `sdk/tests/` for `@example/quality`.  
- For paths not matching this, check for `generated`, `v2`, or `models` directories to assign to `@example/sdk-tooling`.  
- If the path includes `payments` immediately after `sdk/src/` or `sdk/tests/`, assign to `@example/payments`.  
- Default to `@example/core` if none of the above apply.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the path starts with `sdk/tests/` and the filename ends with `.py`, label as `@example/payments`. This is supported by trajectory H03, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` (satisfying `b` and `f`) was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- Other paths starting with `sdk/tests/` but not ending in `.py` (e.g., `.js`, `.md`) may fall under different teams (e.g., `@example/quality` or `@example/core`).  
- Paths with `generated`, `v2`, or `models` directories (conditions `c`, `d`, or `e`) might map to `@example/sdk-tooling`, but this requires further validation.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for File Ownership Determination

**Observation:**  
In trajectory H08, the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled `@example/payments`. This path starts with `sdk/tests/` (condition b is true) and contains directories `v2`, `generated`, and `models` (conditions d, c, and e are true). Despite not satisfying condition a (directory after `sdk/tests/` is not `payments`), the correct label was `@example/payments`.

**Inference:**  
- **Condition b** (path starts with `sdk/tests/`) **AND** **any of c/d/e** (generated, v2, models in the path) → `@example/payments`.  
- This overrides the expectation that `sdk/tests/` might map to `@example/quality` or `@example/sdk-tooling`.  
- **Untested possibilities:** Whether other combinations of conditions (e.g., `b` alone without c/d/e) map to `@example/quality` or `@example/sdk-tooling`.  

**Skill:**  
If a path starts with `sdk/tests/` **and** contains any of the directories `generated`, `v2`, or `models` (at any depth), assign it to `@example/payments`. Otherwise, evaluate other conditions or default to the fallback team.  

**Unresolved Alternatives:**  
- Does `sdk/tests/` without c/d/e map to `@example/quality` or `@example/sdk-tooling`?  
- Is there a hierarchy where `generated/models` directories in `tests` always belong to `@example/payments`?  

**Supporting Trajectory:**  
- H08: Confirmed that `sdk/tests/.../generated/models/...` → `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Induction:**  
If the path starts with `sdk/src/` and the immediate directory after is `payments`, label `@example/payments`. If the path starts with `sdk/tests/` and contains `v2`, label `@example/quality`. If the path contains `models` and ends with `.py`, label `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H12:**  
- Path starts with `sdk/tests/` (fact **b** is true).  
- Contains `v1` (not `v2`, so fact **d** is false).  
- No `models` (fact **e** is false).  
- Filename ends with `.py` (fact **f** is true).  
- No `generated` (fact **c** is false).  

**Conclusion:**  
None of the three conditions (payments, quality, sdk-tooling) were triggered. The default `@example/core` was applied. This aligns with the rule that files in `sdk/tests/` without `v2`, `models`, or `generated` fall under the default.  

**Unresolved Alternatives:**  
- Could `v1` in the path (not `v2`) affect the `quality` condition?  
- Could other combinations of `generated`, `models`, or `v2` override the default?  
- Is `@example/payments` ever triggered for `sdk/tests/` paths?  

**Instance-Specific Guidance:**  
Focus on the presence of `v2`, `models`, or `generated` in the path. For `sdk/tests/` paths, only `v2` triggers `@example/quality`. `@example/payments` applies only to `sdk/src/payments/` paths.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill Induction:**

- **Observation**: The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contains `generated` (fact c) and ends with `.py` (fact f), but the label `@example/sdk-tooling` was incorrectly submitted.  
- **Inference**: The presence of `generated` and `.py` does **not** reliably map to `@example/sdk-tooling` in this case. Instead, the correct label likely depends on deeper context (e.g., the file’s role in code generation workflows or its relation to `orders`/`v1`).  
- **Untested Possibility**: Files under `generated` might belong to `@example/core` if they are auto-generated infrastructure code, not tooling.  
- **Evidence Rules Out**: The assumption that `generated + .py` always maps to `@example/sdk-tooling` is invalid.  

**Provisional Skill:**  
If a file is in `sdk/src` and contains `generated` in its path (fact c), default to `@example/core` unless explicitly tied to tooling logic (e.g., `sdk/tooling/` or `sdk/tests/`).  

**Unresolved Alternative:**  
Files in `generated` might still belong to `@example/sdk-tooling` if they directly support SDK generation workflows (e.g., `codegen/` or `schema/` subdirectories). Further examples are needed to distinguish these cases.  

**Instance-Specific Guidance:**  
For paths in `sdk/src` with `generated` and `.py`, prioritize `@example/core` unless the file is explicitly part of SDK generation tooling (e.g., `sdk/tooling/`).
</trajectory_skill>