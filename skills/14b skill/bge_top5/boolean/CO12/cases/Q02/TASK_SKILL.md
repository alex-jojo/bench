<trajectory_skill id="H03">


### Provisional Skill for Instance-Specific Labeling

**Observations from Trajectory H03:**
- The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` contains the directory `generated` (fact **c**).
- The submitted label `@example/core` was marked incorrect.
- The presence of `generated` suggests the file is part of code generation, which may align with the `@example/sdk-tooling` team.

**Rule Deduction:**
- **Fact c (generated)** is true in this case.
- The default label (`@example/core`) is invalid for paths containing `generated`.
- The correct label for paths with `generated` is **@example/sdk-tooling**.

**Unresolved Alternatives:**
- No other facts (e.g., `v1`, `codecs`, or `orders`) directly map to a team in this instance.
- The absence of `models` (fact **e**) or `v2` (fact **d**) excludes other potential team mappings.

**Instance-Specific Guidance:**
- **If a path contains the directory `generated`**, assign the label `@example/sdk-tooling`.
- Avoid using the default `@example/core` for such paths.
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

<trajectory_skill id="H17">


### Skill for Future Cases
If the path starts with `sdk/tests/` **and** contains a `models` directory component at any depth, assign to `@example/quality`.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
If neither applies, default to `@example/core` unless another condition (e.g., `generated` or `v2`) explicitly matches a team.

**Supporting Evidence**:  
- Trajectory H17: `sdk/tests/payments/v1/custom/models/refund.test.ts` contains `models` (satisfies **e**) and starts with `sdk/tests/` (satisfies **b**). The correct label is `@example/quality`, not `@example/payments`.  
- This overrides the earlier assumption that `payments` in the path implies `@example/payments`.  

**Unresolved Alternatives**:  
- What if `models` is nested under `generated` or `v2`? (e.g., `generated/models/file.py`)  
- Does `v2` or `generated` ever override `models` in determining the team?  

**Instance-Specific Guidance**:  
Prioritize `@example/quality` for test files with `models` in their path, even if they are under `payments`.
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