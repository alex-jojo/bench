<trajectory_skill id="H03">


### Skill: Default to Quality for Payments Module Files Without Specific Indicators

**Observations from H03:**
- Path: `sdk/src/payments/v1/custom/codecs/refund_codec.ts`
- Fact `a` (directory after `sdk/src/` is `payments`) is **true**.
- Fact `f` (filename ends with `.py`) is **false** (filename ends with `.ts`).
- Facts `c` (generated), `d` (v2), and `e` (models) are **false**.
- Submitted label `@example/quality` was **correct**.

**Inference:**
- The three conditions for team assignment likely involve:
  1. `c OR d` → `@example/sdk-tooling`
  2. `e AND f` → `@example/core`
  3. `a AND f` → `@example/payments`
- If none of these are true, the **default** is `@example/quality`.

**Guidance:**
- For files in the `payments` module (`a` is true), **only assign `@example/payments` if the file ends with `.py` (`f` is true)**.
- If `a` is true but `f` is false, and no other conditions (`c`, `d`, `e`) are met, the **default** `@example/quality` applies.
- Unresolved: No evidence yet confirms whether `@example/payments` is ever assigned when `f` is false.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
When a file path starts with `sdk/tests/payments/`, the team is **@example/payments** (condition *a*). The presence of subdirectories like `generated` or `models` does not override this, as condition *a* takes precedence.  

**Observations from H12:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts` satisfies condition *a* (immediately after `sdk/tests/` is `payments`).  
- Incorrect submission of `@example/quality` was ruled out by feedback.  
- Conditions *c* (generated) and *e* (models) are irrelevant here because condition *a* is true first.  

**Unresolved Alternatives:**  
- No evidence rules out other teams for paths with `payments` and `generated/models` (e.g., could `@example/sdk-tooling` own generated code?). However, the task's structure explicitly prioritizes condition *a* over others.  

**Instance-Specific Guidance:**  
Always prioritize condition *a* (direct `payments` module) over subdirectory indicators like `generated` or `models`. Use `@example/payments` for files under `sdk/src/payments/` or `sdk/tests/payments/`.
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

<trajectory_skill id="H17">


**Provisional Skill for Team Assignment**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the file is owned by **@example/payments**.  

**Evidence from Trajectory H17**:  
- Path: `sdk/tests/payments/v2/custom/models/test_refund.py`  
- Condition **a** is satisfied: The directory after `sdk/tests/` is `payments`.  
- This maps directly to `@example/payments`, confirmed by correct feedback.  

**Unresolved Alternatives**:  
- If a file is in `sdk/tests/payments/` but also contains `generated/`, `models/`, or `v2/` in its path, these facts (c, d, e) are not evaluated due to the priority of condition **a**.  
- Files in `sdk/src/` or `sdk/tests/` with non-`payments` directories (e.g., `sdk/tests/core/`) would fall to subsequent conditions or the default.  

**Future Guidance**:  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) first. Only evaluate other facts (e.g., `generated`, `models`, `v2`) if **a** is false.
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