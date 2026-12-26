<trajectory_skill id="H02">


**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), assign the label `@example/sdk-tooling`. This is supported by trajectory **H02**, where the path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` correctly triggered this rule. Other conditions (e.g., presence of `v2`, `generated`, or `models`) are not evaluated in this case due to the early match on **b**. Unresolved alternatives include whether other test paths (e.g., without `payments`) might fall under different teams, but current evidence does not rule this out.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill Induction for Path-to-Team Assignment

**Observations from Trajectory H07**  
- The path `sdk/tests/payments/v2/custom/models/refund.test.ts` was correctly labeled `@example/core`.  
- Key facts:  
  - **b** (starts with `sdk/tests/`) is **true**.  
  - **d** (contains `v2`) and **e** (contains `models`) are **true**.  
  - **a** (immediately after `sdk/src/` or `sdk/tests/` is `payments`) is **true**, but **not** the deciding factor here.  

**Provisional Rule**  
If a file path **starts with `sdk/tests/`** **and** contains either `v2` or `models` in its directory structure, assign it to `@example/core`.  

**Unresolved Alternatives**  
- The presence of `payments` (a) could imply `@example/payments`, but the example shows this is **not** the default outcome when `b` and `(d OR e)` are true.  
- The rule excludes cases where `c` (generated) or `f` (`.py` files) are present, which would trigger `@example/sdk-tooling` instead.  

**Instance-Specific Guidance**  
Prioritize the condition:  
`b AND (d OR e)` → `@example/core`  
This overrides other module-specific rules (e.g., `a`) unless explicitly contradicted by other facts.  

**Caveats**  
- This rule is derived from a single observation and may not generalize to all edge cases (e.g., nested `v2/models` in non-test paths).  
- Further testing is needed to confirm if `@example/core` is the intended team for all test files in `v2/models` directories.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Future Cases

**Observation:**  
The path `sdk/tests/payments/v2/generated/models/refund.test.ts` was correctly labeled `@example/core`. This path satisfies:  
- **Condition b** (`starts with sdk/tests/`)  
- **Condition c** (`contains generated`)  
- **Condition d** (`contains v2`)  
- **Condition e** (`contains models`)  

**Rule Established:**  
If a path **starts with `sdk/tests/`** and **contains any of `generated`, `v2`, or `models`**, label it `@example/core`.  

**Unresolved Alternatives:**  
- What if a path starts with `sdk/tests/` but **does not** contain `generated`, `v2`, or `models`? (Would it fall to `@example/payments` or the default?)  
- What if a path starts with `sdk/src/payments/` (satisfies **a**) but also contains `generated` (satisfies **c**)? (Condition **a** would take precedence over **c** due to evaluation order.)  

**Instance-Specific Guidance:**  
Prioritize the **`sdk/tests/`** prefix with nested `generated`, `v2`, or `models` directories for `@example/core`. Otherwise, use the default or other conditions in order.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), assign to `@example/payments` regardless of other factors like `generated` or `models` (conditions **c**/**e**). These directory components do not override the module ownership determined by **a**.  

**Evidence:**  
- Trajectory H14: Path `sdk/src/payments/v1/generated/models/refund.ts` satisfies **a** (payments module) but also **c** and **e**. The incorrect submission of `@example/sdk-tooling` was ruled out, confirming that **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` would override **a** in other contexts (e.g., paths not under `payments`). Further data is needed to validate this hierarchy.  

**Future Guidance:**  
Prioritize **a** (payments module) first. Only apply **c**/**e** (generated/models) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Path to Team Assignment

**Observations from H15:**
- Path: `sdk/src/payments/v2/generated/codecs/refund_codec.py`
- Facts: `a` (sdk/src/payments), `c` (generated), `d` (v2), `f` (ends with `.py`)
- Correct label: `@example/core`

**Provisional Rule:**
- **Condition 1:** If the path starts with `sdk/tests/` **AND** ends with `.py` → `@example/quality`
- **Condition 2:** If the path contains `generated`, `v2`, or `models` **AND** is **not** in `sdk/src/payments/` → `@example/sdk-tooling`
- **Condition 3:** If the path is in `sdk/src/payments/` **AND** does **not** contain `generated`, `v2`, or `models` → `@example/payments`
- **Default:** `@example/core`

**Explanation for H15:**
- `a` is true (path starts with `sdk/src/payments/`), and `c`/`d` are true (contains `generated` and `v2`). 
- **Condition 3** (`a` and **no** `c/d/e`) is **not** met because `c`/`d` are present. 
- **Condition 2** is **not** met because the path is in `sdk/src/payments/` (so `NOT a` is false). 
- **Condition 1** is false (not in `sdk/tests/`). 
- **Default** (`@example/core`) is applied.

**Unresolved Alternatives:**
- The rule assumes `generated`, `v2`, or `models` in non-`payments` paths imply `@example/sdk-tooling`. This may require testing with other paths to confirm.
</trajectory_skill>