<trajectory_skill id="H01">


### Provisional Skill for This Instance

**Observation:**  
If a file path starts with `sdk/src/payments/` (satisfying condition **a**), the team owning the file is **@example/payments**, not **@example/quality**. This is confirmed by the incorrect submission in **H01**, where the path `sdk/src/payments/v1/generated/models/refund.py` was mislabeled as **@example/quality**.

**Key Rule:**  
- **Condition a** (directory after `sdk/src/` is `payments`) maps directly to **@example/payments**.  
- **Condition b** (path starts with `sdk/tests/`) and **Condition c/d/e/f** (generated, v2, models, .py) are irrelevant here.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., generated models in `v1/` might be edge cases).  
- No explicit rule for `v1/` or `generated` directories overriding **condition a**.  

**Future Guidance:**  
Prioritize **condition a** when the path includes `sdk/src/payments/`. Avoid assuming test files (`sdk/tests/`) or generated models (`generated/`) override this unless explicitly stated.  

**Cited Trajectory:**  
- **H01** confirms that `sdk/src/payments/...` → **@example/payments**.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the path starts with `sdk/tests/` and the filename ends with `.py`, label as `@example/payments`. This is supported by trajectory H03, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` (satisfying `b` and `f`) was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- Other paths starting with `sdk/tests/` but not ending in `.py` (e.g., `.js`, `.md`) may fall under different teams (e.g., `@example/quality` or `@example/core`).  
- Paths with `generated`, `v2`, or `models` directories (conditions `c`, `d`, or `e`) might map to `@example/sdk-tooling`, but this requires further validation.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
When a file is in `sdk/src/payments/...` (satisfies **a**) **and** contains a directory named `models` (satisfies **e**) **and** ends with `.py` (satisfies **f**), prioritize **@example/sdk-tooling** over **@example/payments**.  

**Evidence:**  
- Trajectory H04: Path `sdk/src/payments/v1/custom/models/refund.py` satisfies **a**, **e**, and **f**. Submission of `@example/payments` was marked incorrect, implying **@example/sdk-tooling** is the correct label under these conditions.  

**Unresolved Alternatives:**  
- No explicit rule defines the priority of conditions. The observed behavior suggests **(e AND f)** overrides **a** in this case, but this may not generalize without further data.  

**Instance-Specific Guidance:**  
- If **a** is true **and** **(e OR c OR d)** is also true **and** **f** is true, prefer **@example/sdk-tooling**.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill**: If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/payments` regardless of other directory components (e.g., `generated`, `models`) or filename extensions. This overrides other conditions like `c`, `d`, `e`, or `f`.  
**Supporting Trajectory**: H19 (path: `sdk/src/payments/v1/generated/models/refund.ts` → correct label: `@example/payments`, not `@example/quality`).  
**Unresolved Alternatives**: While `generated` and `models` might suggest `@example/sdk-tooling` or `@example/core`, the presence of `payments` in the immediate `sdk/src/` or `sdk/tests/` directory takes precedence.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for File Ownership Determination

**Observation:**  
The path `sdk/tests/payments/v2/custom/models/refund.test.ts` was correctly labeled `@example/core`. This path satisfies:  
- **Fact b** (starts with `sdk/tests/`),  
- **Fact d** (`v2` in the path), and  
- **Fact e** (`models` in the path).  

**Rule Established:**  
If a path starts with `sdk/tests/` **and** contains either `v2` or `models` (at any depth), it is assigned to `@example/core`.  

**Unresolved Alternatives:**  
- The presence of `payments` in the path (Fact a) might suggest `@example/payments`, but this was **not** the correct label here. This implies that Fact a is **not** evaluated before the `sdk/tests/` condition in the rule hierarchy.  
- The default label (`@example/quality`) is only used if none of the conditions are met.  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` condition with `v2`/`models` over `payments` directory checks. Use `@example/core` for test files in `v2` or `models` subdirectories under `sdk/tests/`.  

**Unconfirmed Possibility:**  
If a path starts with `sdk/src/payments/`, it might still be labeled `@example/payments`, but this requires further testing.
</trajectory_skill>