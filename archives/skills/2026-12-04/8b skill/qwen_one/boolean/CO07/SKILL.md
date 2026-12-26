

Based on the historical submissions, the team ownership is determined by the following priority rules:

1. **Generated Files**: If the path contains the directory `generated` at any depth, the team is **@example/core**.
2. **Payments Directories**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**.
3. **Custom/Codecs**: If the path contains `custom` or `codecs` in the directory structure (excluding `generated`), the team is **@example/quality**.
4. **Default**: If none of the above conditions apply, the team is **@example/sdk-tooling**.

**Unresolved Alternatives**:  
- The presence of `models` in the path sometimes conflicts with other conditions (e.g., `sdk/tests/payments/...` with `models` may default to core, but some cases require exceptions).  
- The exact priority of `generated` vs. other directories (e.g., `models`, `custom`) may need further refinement.  

**Instance-Specific Guidance**:  
- Prioritize `generated` files as core.  
- Use `payments` directories for payments.  
- Default to quality for `custom`/`codecs` in test directories.  
- Reserve `sdk-tooling` for paths not matching the above.  

This skill leverages directory structure and file naming patterns to map paths to teams, with `generated` and `payments` directories taking precedence.