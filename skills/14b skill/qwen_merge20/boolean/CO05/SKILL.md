

# Path-to-Team Mapping Skill for This Instance

**Decision Procedure:**  
1. **Check for `payments` module ownership:**  
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign to **`@example/payments`**.  
   - *Example:* `sdk/tests/payments/v2/generated/models/refund.test.ts` → `@example/payments` (overrides `generated`/`models`).

2. **Check for SDK tooling (generated code):**  
   - If the path contains `generated`, `v2`, or `models` **at any depth** **and** ends with `.py` (conditions **c/d/e** and **f**), assign to **`@example/sdk-tooling`**.  
   - *Example:* `sdk/src/payments/v2/generated/models/refund.py` → `@example/sdk-tooling` (overrides `payments` if `.py` is present).

3. **Check for test files:**  
   - If the path starts with `sdk/tests/` **and** does not meet the above conditions, assign to **`@example/quality`**.  
   - *Example:* `sdk/tests/orders/v1/custom/models/test_dispatch.py` → `@example/quality` (only if no `generated`/`models`/`.py`).

4. **Default to core infrastructure:**  
   - If none of the above apply, assign to **`@example/core`**.  
   - *Example:* `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` → `@example/core` (no `payments`, `generated`, `v2`, or `models`).

---

**Instance-Specific Guidance:**  
- **Prioritize condition a** (payments module) first.  
- **Generated code (`generated`, `v2`, `models`) with `.py` files** (conditions **c/d/e** and **f**) map to **`@example/sdk-tooling`**, even if the path starts with `sdk/tests/`.  
- **Test files** (`sdk/tests/`) map to **`@example/quality`** only if they do not meet the `generated`/`models`/`.py` criteria.  
- **Default to `@example/core`** for all other cases, including paths with `v1`, `orders`, or other non-`payments`/non-test directories.  

**Unresolved Alternatives:**  
- No clear rule for `.py` files in `sdk/src/` or `sdk/tests/` without `generated`/`models`.  
- Conflicts in earlier sources (e.g., H19) suggest further validation is needed for test files with `models` but no `.py`.