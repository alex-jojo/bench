

```markdown
# Team Assignment Skill

**Decision Procedure:**

1. **Check Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
   - Example: `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → `@example/payments`.

2. **Check Condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.  
   - Example: `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` → `@example/quality`.

3. **Check Condition c**: If any directory component is `generated`, assign to `@example/sdk-tooling`.  
   - Example: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `@example/sdk-tooling`.

4. **Check Condition d**: If any directory component is `v2`, assign to `@example/core`.  
   - Example: `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` → `@example/core`.

5. **Check Condition e**: If any directory component is `models`, assign to `@example/sdk-tooling`.  
   - Example: `sdk/src/orders/v1/custom/models/dispatch_codec.py` → `@example/sdk-tooling`.

6. **Default**: Assign to `@example/core` if none of the above conditions apply.  
   - Example: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` → `@example/core`.

**Instance-Specific Guidance:**

- **Condition a** takes precedence over condition b for paths like `sdk/tests/payments/...`.  
- **Condition b** overrides condition a only if the path starts with `sdk/tests/` but not `sdk/tests/payments/`.  
- **Condition c, d, e** are evaluated after conditions a and b, but only if they apply.  
- **Condition f** (filename ending with `.py`) is irrelevant unless it conflicts with other conditions.  
- Conflicts between sources are resolved by prioritizing the majority of evidence and the explicit rules in the task definition.
```