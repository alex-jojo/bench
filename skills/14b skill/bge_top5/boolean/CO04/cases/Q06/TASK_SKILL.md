<trajectory_skill id="H09">


### Provisional Skill for Path-to-Team Mapping

**Rule:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`. This takes precedence over other conditions.  

**Supporting Evidence:**  
- Trajectory **H09** confirms that `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` maps to `@example/payments` because the directory immediately after `sdk/tests/` is `payments` (satisfies **a**).  

**Unresolved Alternatives:**  
- Other paths not starting with `payments` (e.g., `sdk/src/core/`, `sdk/tests/models/`) may require checking subsequent conditions (e.g., **b**, **c**, **d**, **e**, **f**) or defaulting to `@example/core`.  
- The presence of `generated`, `v2`, or `models` in the path (e.g., `sdk/tests/generated/models/file.py`) does not override **a** if **a** is true.  

**Future Guidance:**  
Always prioritize **a** (payment module check) first. If **a** fails, evaluate **b** (test suite check) or other conditions in order.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign it to `@example/payments`. This overrides other conditions (e.g., `v1`, `custom`, or non-`.py` files).  

**Observations from H11:**  
- Path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition **a** (immediate `payments` directory after `sdk/src/`).  
- The incorrect submission `@example/core` ignored this rule, highlighting the need to prioritize condition **a** when `payments` is the direct subdirectory of `sdk/src/` or `sdk/tests/`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v1` or `custom` directories affect team ownership.  
- The role of `.ts` files in team assignment remains untested (condition **f** is not triggered here).  

**Future Guidance:**  
Always check if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` first. If true, assign to `@example/payments`. Only consider other conditions (e.g., `generated`, `models`, `v2`) if **a** and **b** are false.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill:**  
When the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign the label `@example/payments`. This is supported by trajectory **H13**, where the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` triggered condition **a** and was correctly labeled `@example/payments`.  

**Unresolved Alternatives:**  
- If condition **a** is false but **b** (path starts with `sdk/tests/`) and **c**, **d**, or **e** (e.g., `generated`, `v2`, `models`) are true, the label might instead be `@example/sdk-tooling`.  
- If none of **a**, **b**, or **f** (`.py` file) apply, the default label `@example/quality` would be used.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) first. Only evaluate other conditions if **a** is false.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign **@example/payments**. This takes precedence over other conditions.  

**Observations from H16:**  
- Path: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
- Condition **a** is true (immediately after `sdk/tests/` is `payments`).  
- The incorrect submission of `@example/quality` (Condition **b**) was ruled out, confirming that **a** overrides **b**.  

**Unresolved Alternatives:**  
- No evidence yet links `generated`, `v2`, or `models` to `@example/sdk-tooling` in this instance.  
- Default `@example/core` remains untested.  

**Future Guidance:**  
Prioritize Condition **a** (payments module) > Condition **b** (tests) > Condition **c/d/e** (generated/v2/models). Use `@example/core` only when none apply.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Future Cases

**Rule:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign `@example/payments`.  

**Supporting Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v1/custom/models/refund.py` was correctly labeled `@example/payments` because it satisfies condition **a** (the directory after `sdk/src/` is `payments`).  

**Unresolved Alternatives:**  
- Other paths matching conditions **c**, **d**, or **e** (e.g., containing `generated`, `v2`, or `models` directories) may require further testing to confirm their team assignments.  
- The presence of `models` in this path does not override condition **a**, as **a** is evaluated first.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over other conditions. Do not assume `models` or `v2` directories change the team assignment unless **a** is false.
</trajectory_skill>