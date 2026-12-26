<trajectory_skill id="H01">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. Otherwise, if the path contains `generated` or `models` directories, assign to `@example/sdk-tooling`. If the path includes `v2` and ends with `.py`, assign to `@example/core`. Default to `@example/quality`.

**Observations from H01:**  
- Path `sdk/src/payments/v1/generated/models/refund.py` satisfies **a** (starts with `sdk/src/payments`) → should map to `@example/payments`.  
- The submission `@example/sdk-tooling` was incorrect, confirming that **a** takes precedence over **c/e**.  

**Unresolved Alternatives:**  
- Could `generated/models` in deeper directories (e.g., `v1/generated/models`) still trigger **c/e** if **a** is false? Not in this case, as **a** was true.  
- No evidence yet for **d/f** (e.g., `v2/*.py`) or **b** (paths starting with `sdk/tests/`).  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) first. Only evaluate **c/e** (generated/models) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill:  
**When a path starts with `sdk/tests/payments/` (satisfying condition a), the owning team is `@example/payments` regardless of deeper directories like `generated` or `models`.**  

**Evidence from trajectory H04**:  
- Path: `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies **condition a** (starts with `sdk/tests/payments/`) and **fact f** (ends with `.py`).  
- The incorrect submission `@example/core` was ruled out, confirming that **condition a takes precedence** over other factors like `generated`/`models` directories or test files.  

**Unresolved alternatives**:  
- Could `generated`/`models` directories imply a different team (e.g., `@example/sdk-tooling`)? Not ruled out here, but **condition a is explicitly prioritized** in the task rules.  

**Instance-specific guidance**:  
- Always check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` first. If true, assign `@example/payments`.  
- Deeper directories (e.g., `v1`, `generated`, `models`) are irrelevant for this condition.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Path Interpretation for Team Assignment

**Observations:**
- For the path `sdk/src/payments/v2/generated/codecs/refund_codec.ts`, the following facts are true:
  - **a**: The directory immediately after `sdk/src/` is `payments` (satisfies condition a).
  - **c**: A directory component is `generated`.
  - **d**: A directory component is `v2`.

- The submitted label `@example/payments` was marked **incorrect**, indicating that **condition a** was **not the first-matching rule** in the ordered conditions.

**Inference:**
- The presence of **`generated`** and **`v2`** in the path suggests the file is part of **auto-generated tooling** or **SDK infrastructure**, which aligns with `@example/sdk-tooling`.
- The **ordered conditions** likely prioritize **generated code** (`c` and `d`) over `a` (module-specific paths).

**Conclusion:**
- **Correct label**: `@example/sdk-tooling`.
- **Rule**: Files in `sdk/src/payments/v2/generated/...` are owned by `@example/sdk-tooling`, not `@example/payments`.

**Unresolved Alternatives:**
- No evidence rules out `@example/core` as a fallback, but the presence of `generated` and `v2` strongly implies tooling ownership.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path includes any of the `generated`, `v2`, or `models` directories **and** ends with `.py`, assign `@example/sdk-tooling`.  

**Evidence:**  
- **Trajectory H14** confirms this rule:  
  - Path: `sdk/src/payments/v1/custom/models/refund.py`  
  - Contains `models` (satisfies `e`) and ends with `.py` (satisfies `f`).  
  - Matches the condition `(c OR d OR e) AND f` → assigned `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- If a path matches `a` (e.g., `sdk/src/payments/...`) **but** also includes `models`/`generated`/`v2`, it still falls under `@example/sdk-tooling` (not `@example/payments`).  
- No evidence yet confirms whether `@example/core` applies to files without `c`, `d`, `e`, or `f`.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` directories **and** `.py` files first. If unmet, evaluate `a` (payments module) or `b` (tests) next. Default to `@example/core` only when all other conditions fail.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If a file path starts with `sdk/tests/` **and** contains a `models` directory at any depth, assign to `@example/sdk-tooling`.  

**Observations from H19:**  
- Path: `sdk/tests/payments/v2/custom/models/refund.test.ts`  
  - Starts with `sdk/tests/` (b = true)  
  - Contains `models` directory (e = true)  
  - Label: `@example/sdk-tooling` (correct)  

**Unresolved Alternatives:**  
- Could the presence of `payments` (a = true) override this rule? Not in this case, as the first matching condition (b AND e) takes precedence.  
- Other combinations (e.g., `generated` or `.py` files) remain untested.  

**Instance-Specific Guidance:**  
Prioritize `b AND e` over `a` for paths in `sdk/tests/`. Default to `@example/sdk-tooling` only if no other condition applies.
</trajectory_skill>