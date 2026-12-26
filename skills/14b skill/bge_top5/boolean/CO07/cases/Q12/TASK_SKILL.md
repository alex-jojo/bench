<trajectory_skill id="H02">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`, the correct label was `@example/quality`. This aligns with the rule that **paths starting with `sdk/tests/`** are assigned to `@example/quality`.

**Rule Established:**  
- **Condition 1:** If the path starts with `sdk/tests/` → assign to `@example/quality`.  
  (Supported by trajectory ID: `H02`)

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` in the path, or the `payments` module) were not tested in this case.  
- The default team (`@example/core`) remains untested unless no other conditions apply.

**Instance-Specific Guidance:**  
- Prioritize paths starting with `sdk/tests/` for `@example/quality`.  
- For paths not matching this, check for `generated`, `v2`, or `models` directories to assign to `@example/sdk-tooling`.  
- If the path includes `payments` immediately after `sdk/src/` or `sdk/tests/`, assign to `@example/payments`.  
- Default to `@example/core` if none of the above apply.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the path starts with `sdk/tests/` and the filename ends with `.py`, label as `@example/payments`. This is supported by trajectory H03, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` (satisfying `b` and `f`) was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- Other paths starting with `sdk/tests/` but not ending in `.py` (e.g., `.js`, `.md`) may fall under different teams (e.g., `@example/quality` or `@example/core`).  
- Paths with `generated`, `v2`, or `models` directories (conditions `c`, `d`, or `e`) might map to `@example/sdk-tooling`, but this requires further validation.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for File Path to Team Assignment

**Observation:**  
In trajectory H05, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` was correctly labeled as `@example/payments`. The only true fact in this path is **c** ("A directory component is exactly `generated`").

**Rule Induction:**  
If a file path contains the directory component `generated` (fact **c**), assign it to `@example/payments`.

**Supporting Trajectory:**  
- H05: Confirmed that the presence of `generated` in the path maps to `@example/payments`.

**Unresolved Alternatives:**  
- This rule conflicts with the expectation that `generated` might map to `@example/sdk-tooling` (as seen in other examples). However, the feedback confirms `@example/payments` for this case, so the rule is provisionally accepted.  
- No other trajectories are available to test this rule further.  

**Instance-Specific Guidance:**  
For paths containing `generated` at any depth, assign to `@example/payments`. If conflicting evidence arises in future trajectories, re-evaluate the mapping.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Path-to-Team Mapping

**Observation**:  
If a file path contains the directory component `v2` **and** ends with `.py`, it is labeled `@example/quality`. This was confirmed by trajectory **H07**, where `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` triggered this rule.

**Supporting Evidence**:  
- The path includes `v2` (satisfies fact **d**).  
- The filename ends with `.py` (satisfies fact **f**).  
- Neither **a** (directory after `sdk/src/` is `payments`) nor **b** (starts with `sdk/tests/`) were true.  
- The third condition, `(c OR d OR e) AND f`, was true due to **d** and **f**, mapping to `@example/quality`.

**Unresolved Alternatives**:  
- Files with `models` (fact **e**) or `generated` (fact **c**) **and** `.py` (fact **f**) may also trigger this condition.  
- No evidence yet confirms whether `@example/sdk-tooling` or `@example/core` would apply in such cases.  

**Instance-Specific Guidance**:  
- Prioritize **d** (presence of `v2`) and **f** (`.py` files) for `@example/quality`.  
- If **a** or **b** are true, they override this rule.  
- Default to `@example/core` if none of the conditions apply.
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