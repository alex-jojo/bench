<trajectory_skill id="H01">


**Skill for Future Cases:**

When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This takes precedence over other conditions (e.g., presence of `generated`, `v2`, or `models` directories, or `.py` filenames). 

**Evidence from H01:**  
- Path: `sdk/src/payments/v2/generated/codecs/refund_codec.ts`  
- Condition **a** is true (immediately after `sdk/src/` is `payments`).  
- Despite `generated` (c) and `v2` (d) in the path, **a** is evaluated first and determines the label.  

**Unresolved Alternatives:**  
- If a path satisfies **b** (starts with `sdk/tests/`) **and** **a** is false (e.g., `sdk/tests/non-payments/...`), then **b** would apply.  
- If **a** is false and **c**, **d**, or **e** are true **and** **f** is true (e.g., `sdk/src/non-payments/models/file.py`), then **@example/core** or **@example/sdk-tooling** might apply, but this requires further testing.  

**Instance-Specific Guidance:**  
Always prioritize **a** (payments directory) over other conditions. Only consider **c**, **d**, or **e** if **a** is false.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If a file path includes `generated` or `v2` directories **and** ends with `.py`, it belongs to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. Default to `@example/quality` for all other cases.  

**Observation:**  
In trajectory H09, the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` meets **c (generated)**, **d (v2)**, and **f (.py)**. The first condition (`c OR d AND f`) is true, so the correct team is `@example/sdk-tooling`, not `@example/payments`. The submission was incorrect because it prioritized `a` (payments directory) over the earlier condition involving `generated`/`v2` and `.py`.  

**Unresolved Alternatives:**  
- Could `e (models)` override other conditions if present? Not tested here.  
- Does `b (sdk/tests/)` ever take precedence? Not applicable in this case.  

**Future Guidance:**  
Prioritize conditions involving `generated`, `v2`, and `.py` before evaluating `a` (payments). Default to `@example/quality` only if none of the above apply.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill Induction:**

- **Observations from Trajectory H10:**  
  The path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies:  
  - `a` (directory immediately after `sdk/tests/` is `payments`).  
  - `b` (path starts with `sdk/tests/`).  
  - `c` (`generated` is a directory component).  
  - `e` (`models` is a directory component).  
  - `f` (filename ends with `.py`).  

  Despite satisfying `a` (which might suggest `@example/payments`), the correct label was `@example/core`. This implies that **`a` alone is not sufficient** to assign `@example/payments` in this context.  

- **Key Insight:**  
  The presence of `generated` and `models` directories (facts `c` and `e`) and the `.py` extension (fact `f`) likely triggered a **higher-priority condition** (e.g., `@example/sdk-tooling` or `@example/quality`), but the correct label was `@example/core`. This suggests that **none of the three ordered conditions were met**, and the default `@example/core` was used.  

- **Unresolved Alternatives:**  
  - It is unclear whether the conditions for `@example/sdk-tooling` or `@example/quality` were structured to override `a` in this case.  
  - The example does not confirm whether `a` is mapped to `@example/payments` or if it is excluded by other conditions.  

**Guidance for Future Cases:**  
If a path satisfies `a` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`) **but** also includes `generated`/`models` directories and `.py` files, **default to `@example/core`** unless a higher-priority condition explicitly overrides it. This aligns with the observed behavior in H10.  

**Instance-Specific Rule:**  
> For paths in `sdk/tests/payments/` with `generated`/`models` directories and `.py` files, **default to `@example/core`** unless a higher-priority condition explicitly applies.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill for This Instance**  
When a file path starts with `sdk/tests/payments/` (satisfying condition **a**), the correct team is **@example/payments**, not **@example/quality**. This is confirmed by the feedback for trajectory **H13**, where the incorrect submission of `@example/quality` was ruled out.  

**Key Observations**  
- The path `sdk/tests/payments/v1/custom/models/test_refund.py` triggers condition **a** (immediate `payments` directory after `sdk/tests/`).  
- Condition **a** takes precedence over other conditions (e.g., **b**, **c**, **d**, **e**, **f**), so the filename (`test_refund.py`) and deeper directories (e.g., `models`) are irrelevant for this case.  
- **@example/quality** is incorrect here, but alternative mappings (e.g., **@example/sdk-tooling** or **@example/core**) remain untested and unresolved.  

**Future Guidance**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign **@example/payments** unless overridden by a higher-priority condition (not applicable here). Avoid assuming `@example/quality` for test files unless explicitly indicated by other rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Path Ownership for Payments Module

**Observations from H14:**
- The path `sdk/src/payments/v1/generated/models/refund.ts` starts with `sdk/src/payments/`, satisfying **condition a** (directory after `sdk/src/` is `payments`).
- Despite containing `generated` and `models` directories (which would trigger **conditions c** and **e**), **condition a** takes precedence in the evaluation order.
- The correct label is **`@example/payments`**, not `@example/core` or other options.

**Rule:**
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the **`@example/payments`** team owns it, regardless of deeper directories like `generated`, `models`, or `v2`.

**Unresolved Alternatives:**
- No evidence yet confirms whether `v2` or `generated` directories in non-`payments` paths affect ownership.
- Default team assignment remains undefined for paths not matching any condition.

**Instance-Specific Guidance:**
Prioritize **condition a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Later directories like `generated`, `models`, or `v2` do not override this.
</trajectory_skill>