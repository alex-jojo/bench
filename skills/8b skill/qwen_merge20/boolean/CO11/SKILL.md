

## Skill

If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**.  
If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), the team is **@example/quality**.  
If any directory component is `generated`, `v2`, or `models`, the team is **@example/sdk-tooling**.  
If the filename ends with `.py` and none of the above conditions apply, the team is **@example/core**.  
If none of the conditions apply, the default is **@example/core**.  

**Instance-specific guidance**:  
- **Condition a** (payments) takes precedence over **condition b** (tests) and others.  
- **Condition b** (tests) maps to **@example/quality** unless overridden by **condition a**.  
- **Condition c/d/e** (generated, v2, models) map to **@example/sdk-tooling**.  
- **Condition f** (`.py` files) defaults to **@example/core** if no other conditions apply.  

**Unresolved Alternatives**:  
- Conflicts exist between **condition b** mapping to **@example/quality** or **@example/sdk-tooling**. Further observations are needed to resolve this.  
- **Condition c/d/e** may have overlapping priorities, but **@example/sdk-tooling** is consistently applied in examples.  
- The role of **condition f** (`.py` files) remains ambiguous in some contexts.