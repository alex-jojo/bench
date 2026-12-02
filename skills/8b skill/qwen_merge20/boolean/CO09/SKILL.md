

**Skill:**  
When evaluating a file path, follow these steps:  
1. **Condition a** (payments directory): If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
2. **Condition b** (tests): If the path starts with `sdk/tests/` (but not under `sdk/tests/payments/`), assign to `@example/quality`.  
3. **Condition c/d/e** (generated, v2, models): If any of these directories exist at any depth, assign to `@example/sdk-tooling`.  
4. **Default** (filename ends with `.py`): If none of the above, and the filename ends with `.py`, assign to `@example/core`.  

**Guidance:**  
- **Condition a** takes precedence over **b**, even if both are true (e.g., `sdk/tests/payments/...` is mapped to `@example/payments`).  
- **Condition b** applies only to paths starting with `sdk/tests/` and not nested under `payments`.  
- **Condition c/d/e** overrides **b** if present (e.g., `sdk/tests/generated/...` maps to `@example/sdk-tooling`).  
- **Default** applies only when all other conditions fail and the filename ends with `.py`.  

**Unresolved Alternatives:**  
- Conflicts exist in **condition b** mappings (e.g., H17 suggests `@example/sdk-tooling` for `sdk/tests/` paths, but most sources favor `@example/quality`).  
- Interactions between **c/d/e** and **b** (e.g., `sdk/tests/v2/...`) require further validation.  
- Edge cases for non-.py files (e.g., `.ts`, `.md`) are untested.  

**Example Application:**  
- `sdk/tests/payments/v2/test.py` → **@example/payments** (condition a).  
- `sdk/tests/orders/test.py` → **@example/quality** (condition b).  
- `sdk/src/orders/v2/generated/test.py` → **@example/sdk-tooling** (condition c/d/e).  
- `sdk/src/orders/test.py` → **@example/core** (default).