

The skill involves determining ownership based on path components, prioritizing conditions in the order of tests, payments directory, and then generated/models. 

**Skill:**  
When evaluating a file path, prioritize the following conditions in order:  
1. **Tests (`b`)**: If the path starts with `sdk/tests/`, the team is `@example/payments`.  
2. **Payments Directory (`a`)**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/quality`.  
3. **Generated, v2, or Models (`c`, `d`, `e`)**: If any directory component is `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`.  
4. **Default (`.py`)**: If the filename ends with `.py`, the team is `@example/core`.  

**Unresolved Alternatives:**  
- Conflicts arise when paths with `models` or `generated` directories are labeled differently (e.g., `@example/quality` vs. `@example/sdk-tooling`).  
- Test paths without `payments` in the directory (e.g., `sdk/tests/orders/`) may still map to `@example/payments` inconsistently.  

**Guidance:**  
Use the prioritized conditions above, but validate against specific examples like `H06` (models → `@example/quality`) and `H07` (tests + generated → `@example/core`) to resolve ambiguities.