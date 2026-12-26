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

<trajectory_skill id="H12">


### Provisional Skill for Path-to-Team Mapping

**Observation**: When a file path starts with `sdk/tests/`, the correct team is **@example/quality**, not **@example/payments**. This is established by the feedback for trajectory H12, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was incorrectly labeled as `@example/payments`. Since the path satisfies condition **b** (starts with `sdk/tests/`), the team should be **@example/quality**.

**Rule**:  
If a file path **starts with `sdk/tests/`**, assign it to **@example/quality**.  
This overrides other conditions (e.g., presence of `models` or `.py` files) because condition **b** takes precedence in the evaluation order.

**Unresolved Alternatives**:  
- Could there be a scenario where `sdk/tests/` paths belong to **@example/sdk-tooling** or **@example/core**?  
  - Unlikely, as tests are typically managed by the **quality** team.  
- What if a path has both `sdk/tests/` and `payments/`?  
  - Condition **a** would take precedence, but this case does not apply here.  

**Supported by**: Trajectory H12.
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

<trajectory_skill id="H19">


### Provisional Skill for Path-to-Team Assignment

**Observation:**  
The path `sdk/src/orders/v2/generated/models/dispatch.ts` contains the directory components `v2`, `generated`, and `models` (conditions c, d, e). The submission `@example/sdk-tooling` was marked incorrect, indicating that these components do **not** map to `@example/sdk-tooling`. Instead, the correct team is likely `@example/core` (as the presence of `generated`, `v2`, and `models` may indicate code generation or infrastructure work, which aligns with core SDK tooling).

**Rule Established:**  
If a path contains **any** of the directory components `generated`, `v2`, or `models` at any depth, assign to `@example/core`. This overrides other conditions (e.g., `@example/sdk-tooling`).

**Unresolved Alternatives:**  
- Could the presence of `v2` or `models` indicate a different team (e.g., `@example/payments`)? No evidence supports this; the `payments` condition (a) was not met.  
- Could `@example/quality` be relevant? No, as the path does not start with `sdk/tests/` (condition b).  
- Could the file type (`.ts`) override the rule? No, the rule applies regardless of file extension.  

**Instance-Specific Guidance:**  
For paths with `generated`, `v2`, or `models`, prioritize `@example/core`. Default to `@example/sdk-tooling` only if none of these components are present and other conditions (a, b) are unmet.  

**Supporting Trajectory ID:** H19.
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