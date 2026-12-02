

```markdown
## Team Ownership Skill for File Paths

### Priority Rules
1. **Condition a (payments directory)**  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), assign to `@example/payments`.  
   - **Example**: `sdk/src/payments/v2/custom/models/refund_codec.ts` → `@example/payments`  
   - **Override**: This takes precedence over `@example/quality` or `@example/sdk-tooling` (confirmed by H03, H07, H12, H20).  

2. **Condition b (tests directory)**  
   If the path starts with `sdk/tests/` (regardless of deeper directories), assign to `@example/quality`.  
   - **Example**: `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` → `@example/quality`  
   - **Override**: This overrides `@example/payments` only if condition a is not met (H16).  

3. **Condition c/d/e (generated/v2/models directories)**  
   If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
   - **Example**: `sdk/src/payments/v2/generated/models/refund.py` → `@example/sdk-tooling`  
   - **Override**: This overrides `@example/payments` only if condition a is not met (H13, H19).  

4. **Default**  
   If none of the above conditions apply, assign to `@example/core`.  
   - **Example**: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `@example/core` (H18).  

### Resolved Conflicts
- **Condition a > b**: Paths starting with `sdk/tests/payments/` are mapped to `@example/payments` (H03, H07, H12) despite starting with `sdk/tests/`.  
- **Condition b > c/d/e**: Paths starting with `sdk/tests/` (e.g., `sdk/tests/v2/...`) are mapped to `@example/quality` (H14, H16), overriding `generated/v2/models` directories.  
- **Condition c/d/e > a**: Paths with `generated/v2/models` directories (e.g., `sdk/src/payments/v2/generated/...`) are mapped to `@example/sdk-tooling` (H13, H19), overriding `payments` directories.  

### Unresolved Alternatives
- **Nested `payments` directories**: Ambiguity exists if a path contains `payments` in subdirectories (e.g., `sdk/src/payments/payments/...`).  
- **`.py` files**: Condition f (filename ends with `.py`) is not explicitly mapped to a team in the current rules.  
```