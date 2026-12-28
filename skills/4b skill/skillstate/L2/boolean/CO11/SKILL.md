

The decision policy is structured to prioritize checking for the `payments` directory under `sdk/src/` or `sdk/tests/` first, followed by checking for `generated`, `v2`, or `models` in the `sdk/tests/` directory. Paths in `sdk/tests/` without these directories are assigned to `@example/core`, and all other paths default to `@example/quality`. Each public fact is used exactly once across the three conditions, and each label is assigned once.

**Decision Policy:**

1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`**, the team is `@example/payments`.  
2. **Else, if any of the directories `generated`, `v2`, or `models` appear in the `sdk/tests/` directory at any depth**, the team is `@example/sdk-tooling`.  
3. **Else, if the path starts with `sdk/tests/`** (but not in `payments`), the team is `@example/core`.  
4. **Otherwise**, the team is `@example/quality`.  

**Explanation:**  
- **Condition 1** (a) ensures `@example/payments` is checked first, resolving conflicts in feedback.  
- **Condition 2** (c, d, e) prioritizes `sdk-tooling` for `generated`, `v2`, or `models` in `sdk/tests/`, avoiding misassignment in `sdk/src/payments/v2/...`.  
- **Condition 3** (b) handles paths in `sdk/tests/` without `payments`, `generated`, `v2`, or `models` as `@example/core`.  
- **Default** (f) assigns `@example/quality` to all other paths, ensuring consistency with observed feedback.  

This policy aligns with historical data, ensuring accurate classification for all cases.