<trajectory_skill id="H09">


**Skill:**  
If the path does not satisfy condition **a** (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is **not** `payments`), does not satisfy **b** (i.e., does not start with `sdk/tests/`), and does not contain any of **c**, **d**, or **e** (i.e., no `generated`, `v2`, or `models` directories at any depth), **default to `@example/core`**.  

**Observations from Trajectory H09:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- **a** is false (directory after `sdk/src/` is `orders`, not `payments`).  
- **b** is false (starts with `sdk/src/`, not `sdk/tests/`).  
- **c/d/e** are false (no `generated`, `v2`, or `models` directories).  
- **f** is true (ends with `.py`), but **f is not a decision condition**—only **a**, **b**, and **(c/d/e)** are evaluated in order.  

**Unresolved Alternatives:**  
- The presence of `.py` (condition **f**) might suggest `@example/sdk-tooling`, but **f is not a decision rule**.  
- No evidence yet links `v1`, `custom`, or `codecs` to specific teams.  

**Guidance:**  
Stick to the ordered conditions **a → b → (c/d/e)**. If all fail, use the default `@example/core`. Avoid assuming team ownership from filename extensions or unrelated directory names.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Path Interpretation

**Observations from H11:**
- The path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` starts with `sdk/tests/` (fact **b** is true).
- The filename does not end with `.py` (fact **f** is false).
- The path contains a directory component `models` (fact **e** is true).
- The submitted label `@example/payments` was marked **incorrect**.

**Key Inference:**
- **Condition b** (path starts with `sdk/tests/`) maps to a team **other than** `@example/payments`. This rules out the assumption that all `sdk/tests/` paths are owned by `@example/payments`.
- The presence of `models` (fact **e**) may correlate with `@example/core` or `@example/quality`, but this requires further examples to confirm.

**Unresolved Alternatives:**
- The exact mapping of conditions (e.g., `b` alone vs. `b AND e`) to labels is ambiguous.
- No evidence yet links `models` in `sdk/tests/` to a specific team.

**Instance-Specific Guidance:**
- If a path starts with `sdk/tests/`, **do not default to** `@example/payments` unless explicitly confirmed by other conditions.
- Investigate if `models` in `sdk/tests/` consistently maps to `@example/core` or another team in future observations.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Instance-Specific Guidance**  
If a file path starts with `sdk/tests/` (condition **b**) and contains any directory component of `v2`, `models`, or `generated` (conditions **d**, **e**, or **c**), and the filename ends with `.py` (condition **f**), assign it to `@example/sdk-tooling`.  

**Observations from H12**:  
- Path: `sdk/tests/orders/v2/custom/models/test_dispatch.py` satisfies **b** (starts with `sdk/tests/`), **d** (`v2`), **e** (`models`), and **f** (ends with `.py`).  
- The submitted label `@example/core` was incorrect because **b** combined with **d/e/f** triggers **@example/sdk-tooling** (not the default).  

**Unresolved Alternatives**:  
- No evidence rules out `@example/quality` as a fallback if conditions are ambiguous, but the presence of **b** and **d/e/f** strongly implies **sdk-tooling**.  
- Historical feedback for this instance confirms that `@example/core` is invalid here.  

**Future Guidance**:  
Prioritize **b AND (d OR e OR c) AND f** for **@example/sdk-tooling**. Default to **@example/core** only if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If a path starts with `sdk/tests/` (condition b) and contains either `generated` (c) or `v2` (d) at any depth, assign to `@example/sdk-tooling`. This is supported by **trajectory H17**, where the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` satisfied condition b (starts with `sdk/tests/`) and both c (`generated`) and d (`v2`), leading to the correct label.  

**Unresolved alternatives:**  
- Whether other combinations (e.g., `sdk/src/` with `models` or `payments`) map to different labels remains untested.  
- The role of condition a (`payments` as the immediate directory after `sdk/src/` or `sdk/tests/`) is not confirmed here.  

**Instance-specific guidance:**  
Prioritize condition b (path starts with `sdk/tests/`) and check for presence of `generated` or `v2` directories at any depth. If met, assign to `@example/sdk-tooling`. Otherwise, evaluate remaining conditions.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Induction

**Observation:**  
In trajectory `H19`, the path `sdk/src/orders/v2/custom/models/dispatch.py` was correctly labeled `@example/core`. This path includes the presence of `v2` (d), `models` (e), and ends with `.py` (f), but none of the three conditions triggered the labels `@example/payments`, `@example/quality`, or `@example/sdk-tooling`. This implies the conditions were structured to **exclude** these facts in this case, leading to the default label `@example/core`.

**Provisional Skill:**  
If a file path contains `v2` or `models` directories **and** ends with `.py`, but does **not** match any of the three explicit conditions for `@example/payments`, `@example/quality`, or `@example/sdk-tooling`, assign the default label `@example/core`.  

**Unresolved Alternatives:**  
- It is unclear whether the presence of `v2` and `models` alone would trigger a different label under other conditions (e.g., if combined with `generated` or `payments`).  
- The exact structure of the three conditions for this instance remains ambiguous, as the example does not fully align with the stated rules for fact usage.  

**Instance-Specific Guidance:**  
Prioritize the default label `@example/core` for files in non-payments modules with `.py` extensions, unless explicitly matched by other conditions (e.g., `generated` directories or `sdk/tests/`).
</trajectory_skill>