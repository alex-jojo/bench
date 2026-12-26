

### Skill for Team Ownership Assignment

When evaluating the path **`sdk/src/orders/v2/custom/models/dispatch.ts`**, the following decision procedure applies:

1. **Check condition a**:  
   - The directory immediately after `sdk/src/` is `orders`, not `payments`.  
   - **Condition a is false**.

2. **Check condition b**:  
   - The path starts with `sdk/src/`, not `sdk/tests/`.  
   - **Condition b is false**.

3. **Check condition c/d/e**:  
   - The path contains `v2` (condition d) and `models` (condition e) at any depth.  
   - **Condition c/d/e is true**.

4. **Default**:  
   - If all conditions are false, default to `@example/core`.

### Final Decision
Since **condition c/d/e is true**, and **no higher-priority conditions (a or b) override it**, the team is mapped to **`@example/sdk-tooling`**. This aligns with the rule that paths with `v2` or `models` directories (at any depth) are assigned to `@example/sdk-tooling`, unless explicitly overridden by condition a or b.

---

### Key Considerations
- **Condition c/d/e** takes precedence if a and b are false.  
- **Generated**, **v2**, or **models** directories at any depth trigger `@example/sdk-tooling`.  
- **Unresolved ambiguity**: Some examples (e.g., H01) suggest exceptions, but the provided path aligns with the general rule.  

### Final Answer
**@example/sdk-tooling**