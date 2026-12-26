<trajectory_skill id="H01">


### Skill:  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), the file is owned by **@example/payments**. This overrides other conditions like `generated` (c), `v2` (d), or `.py` (f).  

**Evidence**:  
- In **H01**, the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies **a** (starts with `sdk/src/payments`).  
- The incorrect submission `@example/core` was ruled out by feedback, confirming **@example/payments** is the correct team for **a**.  

**Unresolved alternatives**:  
- The presence of `generated` (c) or `v2` (d) might suggest other teams (e.g., tooling or quality), but **a** takes precedence.  
- No evidence yet links `generated`/`v2` to specific teams.  

**Future guidance**: Prioritize **a** (payments directory) over other facts. Use **@example/payments** unless **a** is false.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., satisfies **condition a**), the correct team is **@example/payments**, not @example/quality.  

**Supporting Trajectory ID:** H14  
**Key Evidence:**  
- The path `sdk/src/payments/v1/generated/codecs/refund_codec.py` meets **condition a** (directory after `sdk/src/` is `payments`).  
- The incorrect submission of `@example/quality` was ruled out, confirming that **condition a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` directories) might influence team assignment in different cases, but they are not tested here.  
- The default team (if none of the conditions apply) remains unspecified in this example.  

**Future Guidance:**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` unless a higher-priority condition (e.g., `generated` or `models`) explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill:**  
If the path starts with `sdk/tests/`, assign to `@example/quality`.  

**Supporting Evidence:**  
- Trajectory H17: The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true). The incorrect submission of `@example/payments` was ruled out, implying that **b** maps to `@example/quality` instead.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm whether `sdk/tests/` paths always map to `@example/quality` or if exceptions exist.  
- The presence of `generated`, `models`, and `v2` in the path does not override condition **b** (as per the rule that earlier conditions take precedence).  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) and map them to `@example/quality` unless contradicted by explicit feedback.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the path starts with `sdk/src/payments/` and ends with `.py`, assign to `@example/payments`.  

**Observations from H18:**  
- Path: `sdk/src/payments/v2/custom/codecs/refund_codec.py` satisfies condition **a** (directory after `sdk/src/` is `payments`) and **f** (filename ends with `.py`).  
- The incorrect submission `@example/sdk-tooling` likely prioritized condition **d** (presence of `v2`) over **a**.  
- Correct label is `@example/payments` because **a** and **f** take precedence in the ordered conditions.  

**Unresolved Alternatives:**  
- No explicit rule excludes `@example/core` or `@example/quality` in this case.  
- Future cases must confirm if `v2` or `generated/models` override **a**.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments module) and **f** (Python file) for `@example/payments`. Avoid assuming `v2` implies `@example/sdk-tooling` without explicit rules.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for This Instance**  
If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.  

**Observations from Trajectory H19**  
- Path: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts`  
  - Starts with `sdk/tests/` (condition b is true).  
  - Not under `payments` (condition a is false).  
  - Filename ends in `.test.ts` (not `.py`, so condition f is false).  
- Submitted label `@example/payments` was incorrect, confirming that condition b maps to `@example/quality`, not `@example/payments`.  

**Unresolved Alternatives**  
- No evidence yet for how `sdk/src/` paths or other conditions (c, d, e) map to labels.  
- `@example/sdk-tooling` and `@example/core` remain untested in this instance.  

**Instance-Specific Guidance**  
For paths starting with `sdk/tests/`, default to `@example/quality`. For other paths, evaluate remaining conditions (e.g., `payments` directories, generated files, etc.) in order.
</trajectory_skill>