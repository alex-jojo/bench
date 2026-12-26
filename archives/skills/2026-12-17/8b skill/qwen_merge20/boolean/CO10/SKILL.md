

When evaluating a file path, apply the following conditions in order of priority to determine the owning team:

1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
   - *Example*: `sdk/src/payments/v2/...` → `@example/payments` (overrides `v2` or `generated`).  
   - *Exception*: `sdk/tests/payments/...` is still `@example/payments`, not `@example/quality` (as `a` takes precedence over `b`).

2. **Condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.  
   - *Example*: `sdk/tests/payments/v2/...` → `@example/quality` (but `a` overrides `b` if both apply).  
   - *Exception*: Paths under `sdk/tests/payments/` are explicitly `@example/payments`.

3. **Condition c/d/e**: If the path contains any of the directories `generated`, `v2`, or `models` (at any depth), assign to `@example/core`.  
   - *Example*: `sdk/src/orders/v1/generated/models/...` → `@example/core`.  
   - *Conflict Resolution*: Conflicts with `@example/quality` (e.g., `sdk/tests/generated/...`) are resolved by prioritizing `b` over `c/d/e`.

4. **Condition f**: If the filename ends with `.py` and no prior conditions apply, assign to `@example/sdk-tooling`.  
   - *Example*: `sdk/src/payments/v2/refund.py` → `@example/sdk-tooling` (if `a` is false).  
   - *Default*: If none of the above apply, default to `@example/core`.

---

**Unresolved Conflicts**:  
- **Generated Directories**: Conflicting mappings (e.g., `@example/core` vs. `@example/quality`) arise in paths like `sdk/tests/generated/...`. The priority of `b` over `c` ensures `@example/quality` wins, but deeper nesting (e.g., `sdk/tests/models/...`) could introduce ambiguity.  
- **V2 Directories**: `v2` maps to `@example/sdk-tooling` (H06) unless overridden by `a` (H08).  

**Guidance**:  
- Always prioritize `a` and `b` over `c/d/e` and `f`.  
- For `generated` directories, use `@example/core` unless the path is under `sdk/tests/`, which maps to `@example/quality`.  
- Default to `@example/core` if no conditions match.  

**Final Skill**:  
When evaluating a path, check for `sdk/src/payments/` or `sdk/tests/payments/` first. If not met, check `sdk/tests/` for `@example/quality`. Otherwise, look for `generated`, `v2`, or `models` directories to assign to `@example/core`. If none apply, default to `@example/core` unless the filename ends with `.py`, in which case use `@example/sdk-tooling`.