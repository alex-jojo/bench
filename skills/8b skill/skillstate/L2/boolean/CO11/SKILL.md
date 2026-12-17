

**Decision Policy**  
1. **If any directory component is `generated` (c), `v2` (d), `models` (e), or the filename ends with `.py` (f)**, assign `@example/core`.  
2. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (a)**, assign `@example/payments`.  
3. **If the path starts with `sdk/tests/` (b)**, assign `@example/quality`.  
**Default**: `@example/sdk-tooling`.  

**Rationale**  
- **Condition 1** (c, d, e, f): Prioritizes files with generation, versioning, models, or Python syntax (core team).  
- **Condition 2** (a): Explicitly handles `payments` directories under `sdk/src/` or `sdk/tests/`.  
- **Condition 3** (b): Catches test files not under `payments` (quality team).  
- **Default** (none of the above): Falls back to `@example/sdk-tooling` for ambiguous cases.  

**Uncertainty**  
- Paths with `generated`, `v2`, or `models` under `sdk/tests/payments/` may require reevaluation if they belong to other teams.  
- The default `@example/sdk-tooling` assumes no explicit markers, which may not cover all edge cases.