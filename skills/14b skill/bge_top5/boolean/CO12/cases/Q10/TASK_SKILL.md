<trajectory_skill id="H07">


### Provisional Skill for This Instance

**Observation:**  
If the path starts with `sdk/tests/payments/` (satisfying condition **a**), the correct label is `@example/payments`. This is confirmed by trajectory **H07**, where the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` was correctly labeled as `@example/payments`.

**Rule:**  
- **Condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`.  
- **Untested possibilities:** Whether other conditions (e.g., `generated`, `v2`, or `models` directories) override this rule are not confirmed by this trajectory.  
- **Evidence rules out:** No other label (e.g., `@example/quality`, `@example/sdk-tooling`) is supported for this pattern.  

**Future Guidance:**  
- For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.  
- If a path matches **a** and **b** (e.g., `sdk/tests/payments/...`), prioritize **a** as the first condition.  
- Unresolved: Whether deeper directories (e.g., `generated`, `v2`) affect this rule in other cases.  

**Supporting Trajectory:**  
- **H07** confirms the rule for `sdk/tests/payments/...`.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the file path starts with `sdk/tests/`, assign the label `@example/sdk-tooling`.  

**Supporting Evidence:**  
Trajectory H10 confirms this rule: the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, and the correct label was `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Other paths under `sdk/tests/` (e.g., `sdk/tests/payments/...`) might also fall under `@example/sdk-tooling`, but this has not been tested.  
- Conditions involving `generated`, `v2`, or `models` (facts c, d, e) are not triggered here but remain valid for other cases.  

**Guidance:**  
Prioritize checking if the path starts with `sdk/tests/` first. If true, assign `@example/sdk-tooling` immediately.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill Induction for Path Labeling**

**Observation from H11:**  
The path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` includes a `generated` directory (satisfies **c**) and starts with `sdk/tests/` (satisfies **b**). The submitted label `@example/quality` was **incorrect**, confirming that **c** (presence of `generated`) takes precedence over **b** (starting with `sdk/tests/`).

**Provisional Skill:**  
If a path contains any directory component matching `generated`, `v2`, or `models` (at any depth), label it `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, label it `@example/quality`. If neither applies, default to `@example/core`.  

**Key Evidence:**  
- **H11** confirms `generated` overrides `sdk/tests/` for labeling.  
- Unresolved: How `v2` or `models` interact with other conditions (e.g., `sdk/src/payments/`).  

**Future Guidance:**  
Prioritize **c, d, e** (generated, v2, models) over **b** (sdk/tests/) when evaluating conditions. Use `@example/sdk-tooling` for paths with any of these directories.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the path starts with `sdk/tests/` **and** the directory immediately after `sdk/tests/` is `payments`, assign to `@example/payments`.  

**Supporting Trajectory:**  
- H18: Path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` meets both conditions (starts with `sdk/tests/` and has `payments` as the next directory), and the correct label was `@example/payments`.  

**Unresolved Alternatives:**  
- Could `v2` (fact d) or other directory components affect the team assignment? Not ruled out by this example.  
- What if the path starts with `sdk/src/payments/` instead of `sdk/tests/`? Not tested here.  

**Instance-Specific Guidance:**  
Prioritize paths starting with `sdk/tests/` and containing `payments` as the immediate subdirectory for `@example/payments`. Other conditions (e.g., `generated`, `models`, `v2`) are not decisive in this case.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If a file path starts with `sdk/tests/` (condition **b**) and contains the `generated` directory (condition **c**), but does **not** include `v2` (condition **d**) or `models` (condition **e**), the default team `@example/quality` applies. This overrides the assumption that `generated` in tests maps to `@example/sdk-tooling`.  

**Evidence:**  
- Trajectory H20: Path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` has **b** (true) and **c** (true), but **d** (false) and **e** (false). Feedback confirms `@example/sdk-tooling` is incorrect, implying the default `@example/quality` is correct here.  

**Unresolved Alternatives:**  
- Could **condition 3** involve `v2` or `models` to override the default? Not confirmed by this example.  
- Could **condition 2** prioritize `generated` in tests as `@example/quality`? Possible, but no evidence yet.  

**Instance-Specific Guidance:**  
Avoid mapping `generated` in tests to `@example/sdk-tooling` unless `v2` or `models` are explicitly present. Default to `@example/quality` otherwise.
</trajectory_skill>