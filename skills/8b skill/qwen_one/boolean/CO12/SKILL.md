

The skill is to determine the team based on the presence of specific directory and file patterns, prioritizing the following conditions:

1. **Generated Files**: If the path contains `generated` (at any depth), the team is `@example/core`.  
2. **Payments Directories**: If the path is in `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`.  
3. **Tests Path**: If the path starts with `sdk/tests/` (excluding payments directories), the team is `@example/quality`.  
4. **Custom Directories in SDK**: If the path contains `custom` in `sdk/src/` or `sdk/tests/` (excluding payments), the team is `@example/sdk-tooling`.  
5. **Default**: If none of the above apply, default to `@example/core`.  

**Unresolved Alternatives**:  
- Conflicts arise when paths in `sdk/tests/payments/` with `generated` (e.g., `H05`) map to `@example/core` despite the `tests/payments` structure.  
- Ambiguity in `custom` directories for `sdk/src/payments/` (e.g., `H06` vs. `H15`).  

**Guidance**:  
- Use `generated` as the highest priority for `@example/core`.  
- `payments` directories override other rules.  
- `tests` paths (non-payments) default to `@example/quality`.  
- `custom` in non-payments directories map to `@example/sdk-tooling`.