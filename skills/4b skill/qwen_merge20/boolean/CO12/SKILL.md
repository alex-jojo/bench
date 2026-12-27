

### Skill: Team Assignment Based on Path Conditions

**Conditions Evaluated in Order:**
1. **Condition b** (path starts with `sdk/tests/`) → Team: `@example/quality`  
2. **Condition a** (directory after `sdk/src/` is `payments`) → Team: `@example/payments`  
3. **Condition c** (directory component is `generated`) → Team: `@example/sdk-tooling`  
4. **Condition d** (directory component is `v2`) → Team: `@example/sdk-tooling`  
5. **Condition f** (filename ends with `.py`) → Team: `@example/sdk-tooling`  
6. **Default** (none of the above) → Team: `@example/core`  

**Key Rules:**
- **Condition b** (path starts with `sdk/tests/`) takes precedence over other conditions.  
- **Condition a** (directory after `sdk/src/` is `payments`) is prioritized over `generated`, `v2`, or `.py` if applicable.  
- **Conditions c, d, f** map to `@example/sdk-tooling` if met.  
- **Default** is used only when none of the conditions are satisfied.  

**Unresolved Ambiguities:**
- Conflicts arise when multiple conditions are met (e.g., `sdk/tests/payments/` with `generated` or `v2`).  
- The default team (`@example/core`) is used in cases where conditions are not explicitly met, but this may depend on context not fully defined in the rules.  

**Instance-Specific Guidance:**
- **Test files** (`sdk/tests/...`) are mapped to `@example/quality` if they meet condition b.  
- **Generated** or **v2** directories override other conditions if they appear at any depth.  
- **.py** files are explicitly mapped to `@example/sdk-tooling` if not overridden by other conditions.  

**Final Answer:**  
Use the first applicable condition in the order above. If multiple conditions are met, prioritize the earliest one in the sequence. Default to `@example/core` when no conditions are satisfied.