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

<trajectory_skill id="H04">


**Skill:**  
If a file path contains any of `generated`, `v2`, or `models` directories (at any depth), it belongs to **@example/sdk-tooling**. This overrides the default `@example/core` label.  

**Evidence from H04:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.ts`  
- Contains `v2`, `generated`, and `models` (all satisfy c, d, e).  
- Rule a (payments) and b (tests) are false.  
- The first true condition (c/d/e) maps to **@example/sdk-tooling**, not **@example/core**.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `@example/quality` or `@example/payments`) in this case, but the presence of c/d/e takes precedence.  

**Future Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` in any directory depth. Use **@example/sdk-tooling** for these cases.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for This Instance

**Rule:**  
If the path contains both `v2` and `models` directories at any depth, assign to `@example/core`. If not, check if the path starts with `sdk/src/payments` or `sdk/tests/payments` (assign to `@example/payments`). If there's a `generated` directory, assign to `@example/quality`. Otherwise, default to `@example/sdk-tooling`.

**Supporting Evidence:**  
- Trajectory `H11` shows the path `sdk/src/orders/v2/custom/models/dispatch.ts` contains `v2` and `models` directories, which would trigger the `@example/core` label. The incorrect submission of `@example/sdk-tooling` confirms this rule.

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether `v2` and `models` are checked before `generated` or `payments`) is not fully tested in this trajectory.  
- The role of `filename` (e.g., `.ts` vs. `.py`) in the conditions remains unexplored here.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2` and `models` directories first. If they are present, assign to `@example/core`. Otherwise, follow the fallback logic.
</trajectory_skill>

<trajectory_skill id="H15">


**Provisional Skill for Path-Based Team Assignment**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), assign `@example/core`. This is supported by trajectory H15, where `sdk/src/payments/...` correctly mapped to `@example/core`.  

Other conditions:  
- If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.  
- If any directory component is `generated`, `v2`, or `models` (conditions c, d, e), assign `@example/sdk-tooling`.  
- Default to `@example/payments` if none of the above apply.  

**Unresolved Alternatives**:  
- The mapping of `condition a` to `@example/core` contradicts the intuitive expectation of `@example/payments`. This may reflect a specific organizational structure not captured by the rules.  
- No evidence yet confirms or refutes whether `@example/sdk-tooling` applies to paths with `models` (e.g., `sdk/src/payments/models/...`).  

**Instance-Specific Guidance**:  
Prioritize `condition a` (payments directory) for `@example/core`, even if it seems counterintuitive. Use the other conditions in order unless new feedback contradicts this pattern.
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