

## Skill

If the path contains any directory named `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), the team is `@example/sdk-tooling`.  
If the path starts with `sdk/tests/` (condition **b**), the team is `@example/quality`.  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), the team is `@example/payments`.  
If none of the above conditions are met, the default team is `@example/core`.  

---

## Guidance

- **Prioritize condition c/d/e first** to capture `generated`, `v2`, or `models` directories, which consistently map to `@example/sdk-tooling`.  
- **Condition b (sdk/tests/)** maps to `@example/quality`, but this is overridden by **condition c/d/e** if both apply.  
- **Condition a (payments directory)** maps to `@example/payments` but is overridden by **condition c/d/e** or **condition b** if they appear earlier in the evaluation order.  
- **Default to `@example/core`** if no conditions apply.  

---

## Unresolved Conflicts

- **Condition a** sometimes maps to `@example/payments` (e.g., H01, H08) and other times to `@example/core` (e.g., H06), suggesting ambiguity in its mapping.  
- **Condition b** (sdk/tests/) may map to `@example/quality` or `@example/core` depending on nested directories (e.g., H12, H13).  
- **Condition c/d/e** can map to `@example/sdk-tooling` or `@example/core` depending on context (e.g., H15, H18).  
- **Overriding logic** between conditions (e.g., `v2` vs. `payments`) remains unclear in certain cases.  

---

## Example Application

For a path like `sdk/src/payments/v1/generated/models/refund_codec.ts`:  
- **Condition c/d/e** (generated, models) is true → maps to `@example/sdk-tooling`.  
For a path like `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`:  
- **Condition a** (payments directory) is true → maps to `@example/payments`.  
For a path like `sdk/tests/orders/v2/custom/models/test_dispatch.py`:  
- **Condition c/d/e** (v2, models) is true → maps to `@example/sdk-tooling`.  
For a path like `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`:  
- No conditions apply → defaults to `@example/core`.