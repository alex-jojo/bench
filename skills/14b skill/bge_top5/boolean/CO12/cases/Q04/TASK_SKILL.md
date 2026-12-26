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

<trajectory_skill id="H04">


**Provisional Skill for Path-Based Team Assignment**

- **Observation**: When a file path includes both `v2` and `models` directories **and** ends with `.py`, it is assigned to `@example/sdk-tooling`.  
- **Supporting Trajectory**: H04 (`sdk/src/orders/v2/custom/models/dispatch.py`) satisfies `v2`, `models`, and `.py`, and was correctly labeled `@example/sdk-tooling`.  
- **Unresolved Alternatives**:  
  - Could `v2` or `models` alone trigger this label? Not confirmed (no counterexamples).  
  - Could other combinations (e.g., `generated` + `.py`) also map to `@example/sdk-tooling`? Untested.  
- **Default Behavior**: If none of the conditions match, default to `@example/core`.  

**Guidance for Future Cases**:  
Check for `v2` and `models` in any directory depth **and** a `.py` filename first. If true, assign to `@example/sdk-tooling`. Otherwise, proceed to evaluate other conditions.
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