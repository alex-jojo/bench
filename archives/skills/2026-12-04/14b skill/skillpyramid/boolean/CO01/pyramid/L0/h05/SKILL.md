---
name: CO-co01-h05
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observations from Trajectory H05:**  
- Path: `sdk/tests/orders/v1/custom/models/test_dispatch.py`  
- Correct label: `@example/core`  
- Key facts:  
  - `b` (starts with `sdk/tests/`) is **true**.  
  - `e` (contains `models`) is **true**.  
  - `f` (ends with `.py`) is **true**.  
  - `a` (directory after `sdk/tests/` is `payments`) is **false**.  

**Rule Derivation:**  
1. **Condition 1:** If `a` (payments directory) **and** `f` (Python file), assign to `@example/payments`.  
   - Not triggered here (directory is `orders`, not `payments`).  
2. **Condition 2:** If `b` (starts with `sdk/tests/`) **and** **no** `c`, `d`, or `e` directories, assign to `@example/quality`.  
   - Not triggered here (contains `models`, so `e` is true).  
3. **Condition 3:** If `c`, `d`, or `e` **and** **not** `f` (non-Python file), assign to `@example/sdk-tooling`.  
   - Not triggered here (`f` is true).  
4. **Default:** Assign to `@example/core` if none of the above apply.  

**Conclusion:**  
- Files in `sdk/tests/` with `models` directories **and** Python extensions (`.py`) fall into the **default** (`@example/core`) unless explicitly matched by earlier conditions.  

**Unresolved Alternatives:**  
- Could `@example/quality` override `@example/core` in some cases? No evidence.  
- Could `@example/sdk-tooling` apply to Python files in `models`? Not confirmed; current data shows `@example/core` is correct here.  

**Future Guidance:**  
- For `sdk/tests/` paths with `models` or `v2`/`generated` directories, prioritize `@example/core` unless the file is non-Python (`.json`, `.yaml`, etc.) and matches Condition 3.
