<trajectory_skill id="H09">


**Skill:**  
When a file path starts with `sdk/tests/` and contains both `generated` and `v2` directories (regardless of the immediate subdirectory), the `@example/payments` team is responsible. This applies even if the path does not directly fall under `payments/` (as in H09: `sdk/tests/orders/v2/generated/...`).  

**Supporting Evidence:**  
- **H09** confirms that `@example/payments` is correct for paths in `sdk/tests/.../v2/generated/...` despite not meeting condition `a`.  
- Conditions `b` (starts with `sdk/tests/`) and the presence of `generated`/`v2` (conditions `c` and `d`) likely trigger the `@example/payments` label in this instance.  

**Unresolved Alternatives:**  
- It is unclear whether the presence of `generated`/`v2` alone (without `payments/`) universally maps to `@example/payments` or if other factors (e.g., `tests` vs. `src`) influence the mapping.  
- The role of condition `a` (explicit `payments/` directory) remains ambiguous in this case.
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

<trajectory_skill id="H16">


**Skill:**  
If a file path starts with `sdk/tests/`, assign to `@example/quality`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H16:**  
- The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true), so it maps to `@example/quality`.  
- The presence of `generated` and `models` (conditions **c** and **e**) is irrelevant here because condition **b** is evaluated first.  

**Unresolved Alternatives:**  
- Files in `sdk/src/payments/` (condition **a**) or with `generated`/`models` (conditions **c**/**e**) would override this logic.  
- No evidence yet confirms how `v2` (condition **d**) interacts with other conditions.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/quality`. Use condition **a** for `@example/payments` and condition **c**/**e** for `@example/sdk-tooling`. Default to `@example/core` only when none apply.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill**: Files in `sdk/src` or `sdk/tests` with `generated`, `v2`, or `models` directories and ending in `.py` are owned by `@example/core`.  
**Evidence**: Trajectory H18 confirms this, as `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` was correctly labeled `@example/core`.  
**Unresolved**: Other combinations (e.g., `models` without `v2`) may also fall under this rule, but need further validation.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Induction

**Observations from Trajectory H20:**
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- Conditions evaluated:  
  - **a** (immediate directory after `sdk/src/` is `payments`) → **False** (directory is `orders`).  
  - **b** (path starts with `sdk/tests/`) → **False** (starts with `sdk/src/`).  
  - **c/d/e** (any depth has `generated`, `v2`, or `models`) → **False** (path has `v1`, not `v2`).  
- Default label applied (since all conditions fail).  

**Provisional Skill:**  
If a path does **not** meet condition **a** (directory after `sdk/src/` is `payments`), **b** (starts with `sdk/tests/`), or **c/d/e** (contains `generated`, `v2`, or `models` at any depth), then the **default label** applies. In this case, the submitted label `@example/sdk-tooling` was incorrect, so the **default must map to a different label** (e.g., `@example/core` or `@example/quality`).  

**Unresolved Alternatives:**  
- The exact default label (e.g., `@example/core` vs. `@example/quality`) is not determined by this example alone.  
- Future cases should prioritize checking conditions **a**, **b**, and **c/d/e** first, and use the default only if all fail.  

**Instance-Specific Guidance:**  
- Avoid assuming `@example/sdk-tooling` is the default.  
- Verify if the path’s structure (e.g., `orders`, `v1`) aligns with other teams’ ownership rules (e.g., `@example/core` for SDK infrastructure).
</trajectory_skill>