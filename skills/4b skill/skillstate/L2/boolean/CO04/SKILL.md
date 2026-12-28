

**Decision Policy:**

1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (a), then the team is `@example/payments`.**  
   *(This directly matches the confirmed examples in CO04-005 where paths under `sdk/src/payments/` or `sdk/tests/payments/` are labeled `@example/payments`)*.

2. **If the path starts with `sdk/tests/` (b) and does not contain `payments` (¬a), or contains a `generated` directory (c) or a filename ending with `.py` (f), then the team is `@example/quality`.**  
   *(This aligns with CO04-004 and CO04-006, where paths under `sdk/tests/` without `payments` or containing `generated` are labeled `@example/quality`)*.

3. **If the path contains a `v2` directory (d) or `models` directory (e), then the team is `@example/sdk-tooling`.**  
   *(This matches CO04-007, where paths with `v2` or `models` are labeled `@example/sdk-tooling`)*.

**Default:** If none of the above conditions apply, the team is `@example/core`.  

---

**Explanation of Fact Usage:**  
- **a**: Payments directory after `sdk/src/` or `sdk/tests/` (used in condition 1).  
- **b**: Path starts with `sdk/tests/` (used in condition 2).  
- **c**: `generated` directory (used in condition 2).  
- **f**: Filename ends with `.py` (used in condition 2).  
- **d**: `v2` directory (used in condition 3).  
- **e**: `models` directory (used in condition 3).  

**Label Mapping:**  
- `@example/payments` (condition 1).  
- `@example/quality` (condition 2).  
- `@example/sdk-tooling` (condition 3).  
- `@example/core` (default).  

**Uncertainty:**  
- The default (`@example/core`) is applied only when none of the conditions are met, but no explicit examples are provided for this case.  
- The interaction between `generated` (c) and `sdk/tests/` (b) in condition 2 may occasionally conflict with other rules, but this is resolved by prioritizing condition 1 first.