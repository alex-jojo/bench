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

<trajectory_skill id="H05">


### Provisional Skill for File Path to Team Assignment

**Observation:**  
In trajectory H05, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` was correctly labeled as `@example/payments`. The only true fact in this path is **c** ("A directory component is exactly `generated`").

**Rule Induction:**  
If a file path contains the directory component `generated` (fact **c**), assign it to `@example/payments`.

**Supporting Trajectory:**  
- H05: Confirmed that the presence of `generated` in the path maps to `@example/payments`.

**Unresolved Alternatives:**  
- This rule conflicts with the expectation that `generated` might map to `@example/sdk-tooling` (as seen in other examples). However, the feedback confirms `@example/payments` for this case, so the rule is provisionally accepted.  
- No other trajectories are available to test this rule further.  

**Instance-Specific Guidance:**  
For paths containing `generated` at any depth, assign to `@example/payments`. If conflicting evidence arises in future trajectories, re-evaluate the mapping.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Future Cases

**Provisional Rule:**  
If a file path contains both the `generated` and `v2` directories (regardless of depth), the owning team is **`@example/core`**.  

**Observation from H11:**  
The path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` includes `generated` (c) and `v2` (d), which maps to `@example/core`. This confirms the rule for this case.  

**Unresolved Alternatives:**  
- Other combinations of `generated`, `v2`, or `models` (e) might map to different teams (e.g., `@example/sdk-tooling` or `@example/quality`), but no evidence exists to confirm or rule these out.  
- The presence of `payments` (a) or `sdk/tests` (b) alone does not override the `generated`/`v2` rule in this instance.  

**Instance-Specific Guidance:**  
Prioritize `generated` and `v2` in the path over other directory components when determining the team. If both are present, assign to `@example/core`. If only one is present, further analysis (e.g., filename, deeper directory structure) may be required.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If a file path contains **generated**, **v2**, and **models** directories (conditions c, d, e), the team is **@example/payments**. This is supported by trajectory **H13**, where the path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfied all three conditions and was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- The rule for `@example/payments` may also apply to other combinations of conditions not tested here.  
- No evidence yet links `@example/sdk-tooling` or `@example/quality` to specific conditions.  

**Instance-Specific Guidance:**  
Prioritize checking for **c AND d AND e** (generated, v2, models) first. If true, assign to `@example/payments`. Otherwise, evaluate other conditions.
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