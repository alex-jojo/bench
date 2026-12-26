

### Skill: Determine Team Ownership Based on File Path

**Rule:**  
Evaluate the path in this order:  
1. **If the path contains `models` or `codecs` in any directory component and the filename ends with `.py` or `.ts`, assign to `@example/sdk-tooling`.**  
2. **If the path starts with `sdk/src/payments/` and the filename ends with `.ts`, assign to `@example/payments`.**  
3. **If the path starts with `sdk/tests/`, assign to `@example/quality`.**  
4. **Default to `@example/core` for all other cases.**

---

### Key Observations and Supporting Trajectories:  
- **`@example/sdk-tooling`** is assigned to files with `models`/`codecs` in the path and `.py`/`.ts` extensions (e.g., **H06**, **H13**, **H19**).  
- **`@example/payments`** applies to `sdk/src/payments/` files ending in `.ts` (e.g., **H01**, **H20**).  
- **`@example/quality`** applies to all `sdk/tests/` files (e.g., **H02**, **H05**).  
- **`@example/core`** is the fallback, used for files like **H18** (generated models in `orders`) and **H04** (generated models in `orders` with `.py`).  

---

### Unresolved Alternatives:  
- **Generated files in `payments`** (e.g., **H08**) may conflict with the `@example/sdk-tooling` rule if `models`/`codecs` are present.  
- **Test files in `payments`** (e.g., **H03**) may require additional criteria to distinguish from `@example/quality`.  

Use this rule as a baseline, but verify edge cases with explicit checks for `generated` or `v2` directory components.