

**Skill**:  
If the path starts with `sdk/tests/` (condition **b**), assign to **@example/quality**. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign to **@example/payments**. If any directory component is `generated`, `v2`, or `models` (conditions **c/d/e**), assign to **@example/sdk-tooling**. Otherwise, default to **@example/core**.  

**Priority Order**:  
1. **Condition b** (tests path) → **@example/quality**  
2. **Condition a** (payments directory) → **@example/payments**  
3. **Conditions c/d/e** (generated/v2/models) → **@example/sdk-tooling**  
4. **Default** → **@example/core**  

**Unresolved Alternatives**:  
- The mapping of **condition a** to **@example/payments** or **@example/quality** depends on the directory level (e.g., `sdk/src/payments/` vs. `sdk/tests/payments/`).  
- **Condition c/d/e** may override **condition b** in some contexts (e.g., `sdk/tests/orders/v1/generated/...`), but this requires further validation.  
- The role of **condition a** in paths like `sdk/tests/payments/` remains ambiguous due to conflicting examples (H07 vs. H17).  

**Guidance**:  
- Prioritize **condition b** over **condition a** when both apply (e.g., `sdk/tests/payments/` → **@example/quality**).  
- Use **conditions c/d/e** only if **b** or **a** are not met.  
- Validate edge cases where **generated/v2/models** directories coexist with **tests** or **payments** paths.