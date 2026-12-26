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

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by trajectory H15, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled `@example/quality`. Other conditions (e.g., presence of `v2` or `generated`) are not evaluated here, as the first matching condition (b) determines the label. Unresolved: Whether other paths under `sdk/tests/` might map to different teams, but this case confirms the rule.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for This Instance

**Observations from Trajectory H17:**
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` contains the directory component `models` (fact **e** is true).
- The path starts with `sdk/tests/` (fact **b** is true).
- The filename ends with `.py` (fact **f** is true).

**Condition Evaluation Order:**
1. **Condition 1:** If a directory component is `models` (**e**), assign `@example/core`.
2. **Condition 2:** If the path starts with `sdk/tests/` (**b**), assign `@example/quality`.
3. **Condition 3:** If the filename ends with `.py` (**f**), assign `@example/sdk-tooling`.

**Conclusion:**
- Fact **e** (models in the path) is true and evaluated first, overriding **b** (sdk/tests/). Thus, the correct label is **`@example/core`**, not `@example/quality`.

**Unresolved Alternatives:**
- The condition order could vary (e.g., **b** might be first in other instances). This example confirms that **e** takes precedence here but does not rule out other possibilities for different paths.

**Instance-Specific Guidance:**
- Prioritize directory components like `models` (fact **e**) over `sdk/tests/` (fact **b**) when determining ownership.
</trajectory_skill>