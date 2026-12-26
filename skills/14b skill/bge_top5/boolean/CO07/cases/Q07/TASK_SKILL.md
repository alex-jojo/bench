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

<trajectory_skill id="H15">


### Provisional Skill

**Rule:** If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., condition **a** is satisfied), the team is **@example/payments**. This takes precedence over other conditions like **b** (path starts with `sdk/tests/`) or **c/d/e** (generated, v2, models directories).

**Supporting Evidence:**  
- Trajectory **H15**: The path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies condition **a** (starts with `sdk/tests/payments`). The submission of `@example/quality` was incorrect, confirming that **a** maps to **@example/payments**.

**Unresolved Alternatives:**  
- It is unclear how conditions **b**, **c/d/e**, or the default map to other labels (e.g., `@example/quality`, `@example/sdk-tooling`, `@example/core`). Further observations are needed to disambiguate these cases.  

**Instance-Specific Guidance:**  
- Prioritize condition **a** (payments directory) over **b** (tests root) or **c/d/e** (generated, v2, models).  
- For paths satisfying **a**, label as **@example/payments** unless additional rules override it.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill Induction:**

- **Observation**: The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contains `generated` (fact c) and ends with `.py` (fact f), but the label `@example/sdk-tooling` was incorrectly submitted.  
- **Inference**: The presence of `generated` and `.py` does **not** reliably map to `@example/sdk-tooling` in this case. Instead, the correct label likely depends on deeper context (e.g., the file’s role in code generation workflows or its relation to `orders`/`v1`).  
- **Untested Possibility**: Files under `generated` might belong to `@example/core` if they are auto-generated infrastructure code, not tooling.  
- **Evidence Rules Out**: The assumption that `generated + .py` always maps to `@example/sdk-tooling` is invalid.  

**Provisional Skill:**  
If a file is in `sdk/src` and contains `generated` in its path (fact c), default to `@example/core` unless explicitly tied to tooling logic (e.g., `sdk/tooling/` or `sdk/tests/`).  

**Unresolved Alternative:**  
Files in `generated` might still belong to `@example/sdk-tooling` if they directly support SDK generation workflows (e.g., `codegen/` or `schema/` subdirectories). Further examples are needed to distinguish these cases.  

**Instance-Specific Guidance:**  
For paths in `sdk/src` with `generated` and `.py`, prioritize `@example/core` unless the file is explicitly part of SDK generation tooling (e.g., `sdk/tooling/`).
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