<trajectory_skill id="H02">


**Skill:**  
If a file path contains `generated`, `v2`, and ends with `.py`, assign it to `@example/sdk-tooling`, not `@example/payments`. This overrides the `payments` team rule when the directory after `sdk/src/` is not `payments`.  

**Observations:**  
- Path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` satisfies `generated` (c), `v2` (d), and `.py` (f).  
- Condition `a` (directory after `sdk/src/` is `payments`) is false.  
- The correct team is determined by the first true condition, which here is `c AND d AND f`, mapping to `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No evidence rules out other combinations of conditions (e.g., `models` and `.py` for `@example/core`).  
- Feedback only confirms that `@example/payments` is incorrect for this case.  

**Cite:** Trajectory H02.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign the label `@example/payments`.  

**Observations from H09:**  
- The path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` satisfies condition **a** (directory immediately after `sdk/tests/` is `payments`).  
- The correct label was `@example/payments`, confirming that condition **a** maps to this team.  

**Unresolved Alternatives:**  
- Other conditions (e.g., paths involving `generated`, `v2`, or `models` directories) are not tested here but could affect team assignments in other cases.  
- The default label (if none of the conditions apply) remains unspecified in this example.  

**Guidance:**  
Prioritize condition **a** when evaluating paths under `sdk/src/` or `sdk/tests/`. Use the default only if no conditions apply.
</trajectory_skill>

<trajectory_skill id="H10">


**Provisional Skill:**  
If a path starts with `sdk/tests/payments` (satisfying **a** and **b**), the owning team is **@example/payments**, regardless of other components like `v2` or `.py` files.  

**Supporting Evidence:**  
- Trajectory H10: The path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` starts with `sdk/tests/payments`, satisfying **a** and **b**. The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** and **b** map to **@example/payments**.  

**Unresolved Alternatives:**  
- No evidence yet rules out whether `v2` or `.py` (facts **d** and **f**) might influence team assignment in other contexts. However, in this case, **a** and **b** take precedence.  

**Instance-Specific Guidance:**  
Prioritize **a** and **b** over **d**, **e**, or **f** when determining team ownership. Use **@example/payments** for paths starting with `sdk/tests/payments`.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Future Cases

**Rule:**  
If the path starts with `sdk/tests/`, assign to **`@example/quality`**.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to **`@example/payments`**.  
Otherwise, if any directory component is `generated`, `v2`, or `models` and the filename ends with `.py`, assign to **`@example/sdk-tooling`**.  
Default to **`@example/core`**.

**Supporting Trajectory ID:** H11  
**Observation:**  
The path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` starts with `sdk/tests/`, satisfying the first condition. The submitted label `@example/payments` was incorrect, confirming that paths starting with `sdk/tests/` map to `@example/quality` instead of `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet determines whether `sdk/src/payments/...` maps to `@example/payments` or another label.  
- The interaction between `generated`, `v2`, or `models` directories and `.py` files (for `@example/sdk-tooling`) remains untested.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill

If a file path starts with `sdk/tests/` and the filename does not end with `.py`, label it `@example/core`. This applies to paths like `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` (trajectory H19). 

**Supporting Trajectory ID:** H19  
**Unresolved Alternatives:** Other paths with `sdk/tests/` and `.py` files may fall under different conditions.
</trajectory_skill>