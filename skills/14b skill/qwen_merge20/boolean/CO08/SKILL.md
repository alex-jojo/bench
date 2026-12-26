

# Consolidated Skill for File Ownership Determination

**Decision Procedure:**  
Evaluate the following conditions in **order of priority** and apply the first matching rule. If none apply, use the default.

1. **If** the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**) → assign **@example/payments**.  
   - *Priority*: Condition **a** overrides all others (e.g., `generated`, `v2`, `models`, or `sdk/tests/`).  
   - *Unresolved Conflict*: Some sources (e.g., H19) suggest `sdk/tests/` alone might override **a**, but **a** is explicitly tied to the `payments` module and takes precedence.

2. **Else if** the path contains **any** of `generated`, `v2`, or `models` at any depth (conditions **c**, **d**, or **e**) → assign **@example/core**.  
   - *Priority*: These conditions override **b** (e.g., `sdk/tests/`) and **f** (`.py` files) in many cases (H01, H07, H14).  
   - *Unresolved Conflict*: H19 and H15 suggest that `sdk/tests/` with `v2`/`models` might map to **@example/quality** or **@example/sdk-tooling**, but this is not confirmed.

3. **Else if** the path starts with `sdk/tests/` (condition **b**) → assign **@example/quality**.  
   - *Priority*: Conflicts with H07 and H15, where `sdk/tests/` with `v2`/`models` was labeled **@example/core**.  
   - *Unresolved Conflict*: H19 claims **b** unambiguously maps to **@example/quality**, but other sources suggest exceptions.

4. **Else** → assign **@example/sdk-tooling** (default).  
   - *Exceptions*: Files with `generated`/`v2`/`models` are handled in step 2; `.py` files may fall here if no other conditions apply (e.g., H05).

---

### Key Conflicts and Unresolved Alternatives  
- **Condition a vs. b**:  
  - **a** (payments module) takes precedence over **b** (sdk/tests/), but H19 implies **b** might override **a** in rare cases.  
- **Conditions c/d/e vs. b**:  
  - Some sources (H01, H07) prioritize **c/d/e** (generated/v2/models) over **b**, while others (H19) prioritize **b**.  
- **Generated/v2/models + .py**:  
  - H05 assigns **@example/sdk-tooling** for `generated` + `.py`, but H01 and H07 suggest **@example/core** for `generated`/`v2`/`models` regardless of file type.  

---

### Instance-Specific Guidance  
- **Prioritize** **a** (payments module) first.  
- **Next**, check for **c/d/e** (generated/v2/models) to assign **@example/core**.  
- **Then**, evaluate **b** (sdk/tests/) for **@example/quality**.  
- **Default** to **@example/sdk-tooling** for all other cases.  
- **Note**: Conflicts exist between **b** and **c/d/e**; further data is needed to resolve these ambiguities.