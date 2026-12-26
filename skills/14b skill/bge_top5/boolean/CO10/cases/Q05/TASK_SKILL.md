<trajectory_skill id="H06">


### Provisional Skill for Team Assignment

**Observation:**  
In trajectory H06, the path `sdk/src/payments/v2/custom/models/refund.py` was correctly labeled `@example/sdk-tooling`. This path includes the directory components `v2` and `models` (conditions d and e) and ends with `.py` (condition f). The presence of `v2` or `models` in the path appears to override the module (`payments`) and filename suffix rules, assigning the file to the `@example/sdk-tooling` team.

**Rule Inference:**  
- **Condition 1:** If the path contains `generated`, `v2`, or `models` (any depth), assign to `@example/sdk-tooling`.  
- **Condition 2:** If the path starts with `sdk/tests/`, assign to `@example/quality`.  
- **Condition 3:** If the filename ends with `.py`, assign to `@example/core`.  
- **Default:** Assign to `@example/payments` (e.g., for paths in `sdk/src/payments/` without `v2`/`models`).  

**Evidence & Alternatives:**  
- **Supported:** The presence of `v2`/`models` in H06 confirms the first condition.  
- **Unresolved:** No evidence yet rules out other combinations (e.g., `generated` files in `sdk/tests/` might conflict with Condition 1 and 2).  
- **Untested Possibilities:** Files in `sdk/src/payments/` without `v2`/`models` may default to `@example/payments`, but this has not been observed.  

**Instance-Specific Guidance:**  
Prioritize `generated`, `v2`, or `models` in the path for `@example/sdk-tooling`. Use `sdk/tests/` for `@example/quality`, and `.py` filenames for `@example/core`. Default to `@example/payments` only when none of these apply.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Path to Team Assignment

**Observation**: When a path starts with `sdk/tests/payments/...` (e.g., `sdk/tests/payments/v2/custom/models/test_refund.py`), **condition a** is satisfied, and the team is determined solely by the `payments` directory. Other components like `v2`, `models`, or `.py` filenames are irrelevant. 

**Rule**:  
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to **@example/payments** immediately, ignoring all other path components. This overrides other conditions (e.g., `v2`, `models`, or test files).

**Unresolved Alternative**:  
The presence of `v2` or `models` might suggest a different team (e.g., `@example/core` or `@example/sdk-tooling`), but **condition a** explicitly takes precedence. This is confirmed by the feedback on H07, where `@example/sdk-tooling` was incorrect despite `v2/models` in the path.

**Example**:  
- `sdk/tests/payments/v2/models/test_refund.py` → **@example/payments**  
- `sdk/src/payments/models/refund.py` → **@example/payments**  
- `sdk/tests/generic/v2/models/file.py` → **@example/core** (if condition a is not met).  

**Caveat**:  
Always check for `payments` immediately after `sdk/src/` or `sdk/tests/` first. If found, no further analysis is needed.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**), the owning team is **@example/payments**, regardless of deeper directories like `v2`, `generated`, or `models`. Even if the file ends in `.py` (condition **f**) or contains `generated`, `v2`, and `models` (conditions **c**, **d**, **e**), **a** takes precedence.  

**Observation from H08:**  
- Path: `sdk/src/payments/v2/generated/models/refund.py` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- Submission of `@example/core` was incorrect because **a** unambiguously maps to `@example/payments`.  

**Unresolved Alternative:**  
If **a** were overridden by a higher-priority condition (e.g., `generated + v2 + models`), but this case confirms **a** is prioritized. No evidence supports such an override here.  

**Future Guidance:**  
Always prioritize **a** (immediate `payments` directory) over other conditions. Use `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
When the path starts with `sdk/src/payments/` (satisfying **a**), the correct label is **@example/payments**, regardless of other directory components like `generated`, `v2`, or `models`.  

**Evidence:**  
- Trajectory H12: Path `sdk/src/payments/v2/generated/models/refund.ts` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- Incorrect submission of `@example/quality` was ruled out by feedback, confirming that **a** maps to **@example/payments**.  

**Unresolved Alternatives:**  
- The presence of `generated`, `v2`, and `models` (conditions **c**, **d**, **e**) might suggest other teams, but these are evaluated **after** **a** in the ordered conditions.  
- No evidence yet confirms how **b** (paths starting with `sdk/tests/`) or other combinations map to labels.  

**Guidance:** Prioritize **a** for `sdk/src/payments/` paths; default to **@example/core** only if none of **a**, **b**, or **c/d/e** apply.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Path Evaluation**  
If the path starts with `sdk/tests/`, the team is `@example/quality` (not `@example/payments`), even if the path includes `payments` as a subdirectory. This overrides other conditions like directory components (`v2`, `models`) or filename patterns.  

**Evidence from Trajectory H16**:  
- Path: `sdk/tests/payments/v2/custom/models/refund.test.ts`  
- `sdk/tests/` prefix triggers condition **b** (path starts with `sdk/tests/`), mapping to `@example/quality`.  
- Submission of `@example/payments` was incorrect, confirming that the `sdk/tests/` prefix takes precedence over `payments` subdirectories.  

**Unresolved Alternatives**:  
- Could conditions involving `v2` or `models` override `sdk/tests/`? No evidence for this yet.  
- Could `payments` subdirectories under `sdk/tests/` ever map to `@example/payments`? Unconfirmed; current data suggests `@example/quality` is the only valid mapping for `sdk/tests/`.  

**Future Guidance**:  
Prioritize the `sdk/tests/` prefix as a definitive indicator of `@example/quality`, regardless of nested directories like `payments`, `v2`, or `models`.
</trajectory_skill>