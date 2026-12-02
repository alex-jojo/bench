

# Skill for File Ownership Determination in This Instance

## **Decision Procedure**

Evaluate the following conditions in **order of precedence**, applying the first matching condition:

1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), **assign to `@example/payments`**.  
   - This overrides all other conditions (e.g., `generated`, `models`, `.py`, or `sdk/tests/` prefixes).  
   - **Example**: `sdk/tests/payments/v1/...` → `@example/payments`.

2. **Condition b + c/d/e**: If the path starts with `sdk/tests/` **and** contains any of `generated`, `v2`, or `models` (at any depth), **assign to `@example/sdk-tooling`**.  
   - **Example**: `sdk/tests/orders/v2/generated/models/...` → `@example/sdk-tooling`.

3. **Condition b + f**: If the path starts with `sdk/tests/` **and** the filename ends with `.py` (or similar), **assign to `@example/core`**.  
   - **Example**: `sdk/tests/payments/v1/...test.py` → `@example/core`.

4. **Condition b (without c/d/e/f)**: If the path starts with `sdk/tests/` but does **not** meet the above conditions, **assign to `@example/quality`**.  
   - **Example**: `sdk/tests/orders/...` → `@example/quality`.

5. **Condition c/d/e**: If the path contains `generated`, `v2`, or `models` **and** does **not** meet earlier conditions, **assign to `@example/payments`**.  
   - **Example**: `sdk/src/orders/v2/models/...` → `@example/payments`.

6. **Condition f**: If the filename ends with `.py` **and** no prior condition matches, **assign to `@example/sdk-tooling`**.  
   - **Example**: `sdk/src/orders/utils.py` → `@example/sdk-tooling`.

7. **Default**: If none of the above apply, **assign to `@example/core`**.

---

## **Unresolved Conflicts & Alternatives**

- **Condition a vs. `@example/core`**: Some sources (e.g., H20) suggest that `sdk/tests/payments/...` might map to `@example/core`, but this contradicts the majority of sources (H01, H09, H15, H17) that prioritize `@example/payments`.  
  - **Guidance**: Prioritize `@example/payments` for paths under `sdk/src/payments/` or `sdk/tests/payments/` unless explicitly contradicted by new feedback.

- **`generated`/`models`/`v2` vs. `@example/sdk-tooling`/`@example/core`/`@example/payments`**:  
  - H06, H10, H11, and H18 suggest different mappings depending on context (e.g., `sdk/tests/` vs. `sdk/src/`, presence of `.py`).  
  - **Guidance**: Use the explicit order above, noting that `generated`/`models`/`v2` in `sdk/tests/` typically map to `@example/sdk-tooling`, while in `sdk/src/` they may map to `@example/payments` or `@example/sdk-tooling` based on filename and other factors.

- **`.py` files in `sdk/src/`**: H07 and H18 suggest these may map to `@example/quality` or `@example/sdk-tooling`, but no definitive rule exists.  
  - **Guidance**: Follow the order above, defaulting to `@example/sdk-tooling` for `.py` files unless overridden by `condition a` or `condition b + f`.

---

## **Instance-Specific Examples**

- `sdk/src/payments/v1/generated/models/refund.py` → `@example/payments` (condition a).  
- `sdk/tests/orders/v2/generated/models/test_codec.py` → `@example/sdk-tooling` (condition b + c).  
- `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` → `@example/core` (condition b + f).  
- `sdk/src/orders/v2/generated/models/dispatch.ts` → `@example/payments` (condition c/d/e).  
- `sdk/src/orders/utils.py` → `@example/sdk-tooling` (condition f).  
- `sdk/src/core/config.py` → `@example/core` (default).

---

## **Future Guidance**

- **Prioritize condition a** for `payments` directories.  
- **Treat `sdk/tests/` with caution**: Its mapping depends on nested directories and file types.  
- **Document conflicts** (e.g., `@example/core` vs. `@example/payments` for `sdk/tests/payments/...`) and validate with new feedback.