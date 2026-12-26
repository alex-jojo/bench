

Based on the analysis of historical submissions and feedback, the skill involves prioritizing specific directory structures and file naming patterns to determine team ownership. Here's the derived skill:

---

### **Skill: Determine Team Ownership Based on Path Patterns**
1. **Priority 1 (Payments Team):**  
   If the path starts with `sdk/src/payments/` (exactly), the file belongs to `@example/payments`.  
   *Example:* `sdk/src/payments/v2/custom/codecs/refund_codec.ts` → `@example/payments`.

2. **Priority 2 (Quality Team):**  
   If the path starts with `sdk/tests/` (exactly), the file belongs to `@example/quality`.  
   *Example:* `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → `@example/quality`.

3. **Priority 3 (Core Team):**  
   If any directory component is `generated`, `v2`, or `models` (at any depth), the file belongs to `@example/core`.  
   *Example:* `sdk/src/orders/v1/generated/models/dispatch.ts` → `@example/core`.

4. **Default (SDK-Tooling Team):**  
   If none of the above conditions are met, the file belongs to `@example/sdk-tooling`.  
   *Example:* `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` → `@example/sdk-tooling`.

---

### **Unresolved Alternatives**
- **Ambiguity in `generated`/`v2`/`models`**: Files in `generated` directories might sometimes belong to `@example/sdk-tooling` (e.g., H04). However, the pattern of `generated` directories consistently aligns with `@example/core` in most cases.  
- **Edge Cases**: Files in `sdk/tests/` with `generated` or `models` (e.g., H10) are labeled `@example/quality`, suggesting that `tests` takes precedence over `generated`/`models` in this context.  

This skill leverages the hierarchy of conditions (payments > tests > generated/v2/models) and defaults to `@example/sdk-tooling` for unclassified paths.