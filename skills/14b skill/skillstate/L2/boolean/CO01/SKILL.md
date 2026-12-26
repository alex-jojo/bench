

**Decision Policy:**  
For a given file path:  
1. If **a** is true (immediate `payments` directory after `sdk/src/` or `sdk/tests/`), assign **@example/payments**.  
2. Else if **b** (path starts with `sdk/tests/`) AND **d** (contains `v2`), assign **@example/quality**.  
3. Else if **c** (contains `generated`) AND **e** (contains `models`), assign **@example/sdk-tooling**.  
4. Default to **@example/core** (when none of the above apply, including if the filename ends with `.py` per **f**).  

**Rationale:**  
- **Condition 1 (a → @example/payments):** Confirmed by CO01-006, where paths in `payments` override other factors like `generated`/`v2`/`models`.  
- **Condition 2 (b & d → @example/quality):** Matches CO01-007, where `sdk/tests/` + `v2` consistently maps to quality.  
- **Condition 3 (c & e → @example/sdk-tooling):** Aligns with CO01-001, where `generated`/`models` in non-`payments` paths map to `@example/sdk-tooling`.  
- **Default (core):** Covers remaining cases, including `.py` files (via **f**) and paths not meeting earlier conditions.  

**Uncertainty:**  
- **Conflict in CO01-005:** Paths with **a** (payments) and **c/d/e** (generated/v2/models) were labeled **@example/core**, contradicting the prioritization of **a**. This suggests **c/d/e** may override **a**, but the evidence is ambiguous.  
- **Role of **f** (`.py`):** The default includes `.py` files, but **f** is not explicitly used in conditions. This may misclassify non-`.py` files in `generated/models` (e.g., `.test.ts`).  

**Fact Usage:**  
- **a, b, c, d, e, f** are each used exactly once (via conditions and implicit default).