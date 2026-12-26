

**Decision Policy:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign to **@example/payments**. If the path starts with `sdk/tests/` (condition **b**) and contains `generated` (condition **c**) or `models` (condition **e**), assign to **@example/sdk-tooling**. If the path contains `v2` (condition **d**) and the filename ends with `.py` (condition **f**), assign to **@example/quality**. Otherwise, default to **@example/core**.  

**Conditions and Labels:**  
1. **a** → **@example/payments**  
2. **b AND (c OR e)** → **@example/sdk-tooling**  
3. **d AND f** → **@example/quality**  
4. **Default** → **@example/core**  

**Facts Used:**  
- a, b, c, d, e, f (each used once across conditions).  
- Labels: @example/payments, @example/sdk-tooling, @example/quality, @example/core (each used once).  

**Uncertainty:**  
- The rule assumes **a** alone maps to **@example/payments**, but counterexamples (e.g., `sdk/tests/payments/...` labeled **@example/core**) suggest exceptions exist.  
- **Condition 3** (d AND f → quality) lacks explicit training data validation, relying on inferred patterns from `v2` and `.py` files.  
- Conflicts between **a** and other conditions (e.g., `payments` paths with `generated`/`models` directories) are unresolved without additional constraints.