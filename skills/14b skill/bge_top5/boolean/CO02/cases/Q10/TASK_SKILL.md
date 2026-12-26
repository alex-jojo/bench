<trajectory_skill id="H01">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path includes the directory component `models` (condition **e**), it is assigned to `@example/sdk-tooling`, **regardless of** whether the path starts with `sdk/src/payments/` (condition **a**). This overrides the initial assumption that `payments` directories map to `@example/payments`.

**Supporting Evidence:**  
- **Trajectory H01** shows a file in `sdk/src/payments/v2/custom/models/refund.ts` was incorrectly labeled `@example/payments`. The presence of `models` in the path (condition **e**) indicates the correct label is `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- The rule for `models` (condition **e**) may also apply to files in `sdk/tests/` or other directories.  
- No evidence yet confirms whether `v2` (condition **d**) alone affects team assignment.  

**Instance-Specific Guidance:**  
Prioritize **condition e** (presence of `models` in any directory) over **condition a** (paths starting with `sdk/src/payments/`). If `models` is present, assign to `@example/sdk-tooling`. Otherwise, follow the default or other conditions.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Path-to-Team Mapping

**Observations from Trajectory H09:**
- Path: `sdk/src/payments/v2/generated/models/refund.py`
- Submitted label: `@example/core` (incorrect)
- Correct label: `@example/payments` (based on rule **a** and **f**)

**Key Rules Established:**
1. **If the path starts with `sdk/src/payments/` (satisfies **a**) and the filename ends with `.py` (**f**), assign to `@example/payments`.  
   - Example: `sdk/src/payments/v2/generated/models/refund.py` → `@example/payments` (correct label).

2. **If any directory component is `generated`, `v2`, or `models` (satisfies **c**, **d**, or **e**), assign to `@example/sdk-tooling`** (only if no higher-priority condition applies).  
   - Example: `sdk/src/payments/v2/generated/models/refund.py` also satisfies **c**, **d**, **e**, but **a** and **f** take precedence.

3. **If the path starts with `sdk/tests/` (**b**), assign to `@example/quality`.**  
   - Example: `sdk/tests/payments/model.py` → `@example/quality`.

4. **Default**: Assign to `@example/core` only if none of the above conditions are met.  
   - Example: `sdk/src/utils/config.py` → `@example/core`.

**Unresolved Alternatives:**  
- No evidence yet confirms whether **c**, **d**, or **e** alone (without **a** or **b**) would override **f**.  
- The exact priority of conditions (e.g., whether **a** and **f** always override **c**/**d**/**e**) requires further testing.  

**Future Guidance:**  
- Prioritize **a** (path under `sdk/src/payments/` or `sdk/tests/payments/`) and **f** (`.py` files) first.  
- Use **c**, **d**, or **e** only if **a**/**b** are false.  
- Avoid defaulting to `@example/core` unless all conditions fail.  

**Cited Trajectory:** H09.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` (condition **a**). This overrides other conditions like **f** (`.py` files) or defaults.  

**Observations from Trajectory H13:**  
- The path `sdk/src/payments/v1/custom/codecs/refund_codec.py` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- The incorrect submission `@example/core` was ruled out by feedback, confirming **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated`, `v2`, or `models` directories) in deeper paths.  
- `@example/core` might apply to files outside `payments` directories, but this case explicitly triggers **a**.  

**Future Guidance:**  
Prioritize **a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`. Only consider other conditions if **a** is false.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the path starts with `sdk/tests/` **and** the filename ends with `.py`, assign to `@example/quality`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (assign to `@example/payments`). If neither, check for any occurrence of `generated`, `v2`, or `models` in the path (assign to `@example/sdk-tooling`). Default to `@example/core` if none apply.  

**Supporting Trajectory:**  
- H14: `sdk/tests/payments/v1/.../test_refund_codec.py` → satisfies `sdk/tests/` (b) and `.py` (f) → `@example/quality` confirmed.  

**Unresolved Alternatives:**  
- No evidence yet for when `generated`, `v2`, or `models` occur without `sdk/tests/` or `payments`.  
- No examples of `@example/core` being used.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Path Analysis for Team Assignment

**Observations from H17:**
- Path: `sdk/src/payments/v2/custom/models/refund.py` satisfies **a** (payments directory), **d** (v2), **e** (models), and **f** (.py).
- Correct label: `@example/core`.

**Rule Derivation:**
1. **Condition 1:** If a path contains **both `v2` (d)** and **`models` (e)** directories → assign to `@example/core`.
   - Example: H17's path meets this condition, overriding the presence of `payments` (a).
2. **Condition 2:** If the path is in `payments` (a) and ends with `.py` (f) → assign to `@example/payments`.
3. **Condition 3:** If the path starts with `sdk/tests/` (b) or includes `generated` (c) → assign to `@example/quality`.
4. **Default:** If none of the above apply → `@example/sdk-tooling`.

**Unresolved Alternatives:**
- The role of **c** (`generated`) is untested in this instance but must appear in one of the conditions (per the task structure).
- The interaction between `payments` (a) and `v2/models` (d/e) remains a priority in the hierarchy.
</trajectory_skill>