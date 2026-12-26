

# Unified Skill for Path-to-Team Mapping

## **Decision Procedure**

1. **Check for `payments` module ownership** (Condition **a**):  
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly** `payments`), **assign to `@example/payments`**.  
   - **This overrides all other conditions** (e.g., `generated`, `v2`, `models`, or `sdk/tests/` alone).

2. **Check for test suite ownership** (Condition **b**):  
   - If the path starts with `sdk/tests/` **and** **a** is false, **assign to `@example/quality`**.  
   - **This includes paths like `sdk/tests/orders/...` or `sdk/tests/v2/...`**.  
   - The presence of `generated`, `v2`, or `models` in test paths **does not override this rule** (e.g., `sdk/tests/v2/generated/...` still maps to `@example/quality`).

3. **Check for SDK tooling ownership** (Conditions **c**, **d**, **e**):  
   - If any directory component (at any depth) is `generated`, `v2`, or `models`, **assign to `@example/sdk-tooling`**.  
   - **This applies to all non-test paths** (e.g., `sdk/src/orders/v2/...`, `sdk/src/payments/models/...`, or `sdk/src/generated/...`).

4. **Default to core ownership** (No conditions met):  
   - If none of the above apply, **assign to `@example/core`**.  
   - This includes paths like `sdk/src/orders/...`, `sdk/src/...` without `payments`, or `sdk/src/...` with `.ts`/`.py` files unless paired with other conditions.

---

## **Instance-Specific Guidance**

- **Prioritize `payments` directories** (condition **a**) first, as they override all other conditions.  
- **Test paths (`sdk/tests/...`)** are **always** mapped to `@example/quality`, regardless of other components like `generated` or `models`.  
- **Generated/v2/models directories** (conditions **c**, **d**, **e**) map to `@example/sdk-tooling` **only if** they are not in a `payments` directory (condition **a**) or a test path (condition **b**).  
- **File extensions** (e.g., `.py`) **do not independently determine ownership** unless paired with other conditions (e.g., `payments` + `.py` → `@example/payments`).  

---

## **Unresolved Alternatives**

- **Test paths with `generated`/`models`**: While `@example/quality` is assigned for test paths, it is unclear if `generated`/`models` in test paths could map to `@example/sdk-tooling` instead. This requires further observation.  
- **Non-test paths with `payments` and `generated`/`models`**: Condition **a** (payments) takes precedence, but it is unclear if `generated`/`models` in payments directories could map to `@example/sdk-tooling` instead.  

---

## **Examples**

- `sdk/src/payments/v2/generated/codecs/refund_codec.py` → `@example/payments` (condition **a**).  
- `sdk/tests/orders/v2/generated/models/test_dispatch.py` → `@example/quality` (condition **b**).  
- `sdk/src/orders/v2/generated/models/dispatch.ts` → `@example/sdk-tooling` (conditions **c**, **d**, **e**).  
- `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` → `@example/core` (default).