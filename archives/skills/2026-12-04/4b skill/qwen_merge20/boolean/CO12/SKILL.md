

### Skill: Determining Team Ownership Based on File Path Conditions

**Procedure:**

1. **Check Condition a**:  
   - If the path starts with `sdk/src/` and the immediate next directory is `payments`, assign `@example/payments`.  
   - Example: `sdk/src/payments/...` → `@example/payments`.

2. **Check Condition b**:  
   - If the path starts with `sdk/tests/`, assign `@example/quality`.  
   - Example: `sdk/tests/orders/...` → `@example/quality`.

3. **Check Condition c**:  
   - If any directory component is `generated`, assign `@example/sdk-tooling`.  
   - Example: `sdk/src/orders/v1/generated/...` → `@example/sdk-tooling`.

4. **Check Condition d**:  
   - If any directory component is `v2`, assign `@example/core`.  
   - Example: `sdk/src/orders/v2/...` → `@example/core`.

5. **Check Condition e**:  
   - If any directory component is `models`, assign `@example/core`.  
   - Example: `sdk/src/orders/models/...` → `@example/core`.

6. **Default**:  
   - If none of the above conditions are met, assign `@example/core`.  
   - Example: `sdk/src/orders/...` (no `payments`, `generated`, `v2`, or `models`) → `@example/core`.

**Key Notes:**  
- Conditions are evaluated in **order**: a → b → c → d → e.  
- If a condition is met, it **overrides** all subsequent conditions.  
- The filename format (e.g., `.py` vs. `.ts`) is **irrelevant** to team assignment.  
- Conflicts in sources (e.g., `generated` leading to `@example/core` or `@example/sdk-tooling`) are resolved by **strictly following the condition order**.  

**Example Application:**  
For the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`:  
- **Condition a**: Fails (`orders` ≠ `payments`).  
- **Condition b**: Fails (path does not start with `sdk/tests/`).  
- **Condition c**: Satisfied (`generated` is present).  
- **Team**: `@example/sdk-tooling`.  

For the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`:  
- **Condition a**: Fails.  
- **Condition b**: Fails.  
- **Condition c**: Fails.  
- **Condition d**: Satisfied (`v2` is present).  
- **Team**: `@example/core`.  

**Unresolved Ambiguities:**  
- If a path satisfies **both** `generated` (c) and `v2` (d), **condition c takes precedence** due to the ordered evaluation.  
- The default `@example/core` is used only when **none** of the conditions (a–e) are met.  

**Final Answer:**  
The team is determined by the first applicable condition in the order: `a → b → c → d → e`. If none apply, the default `@example/core` is used.