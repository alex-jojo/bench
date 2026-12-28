

The decision policy is structured to prioritize conditions based on the public facts and observed outcomes. Each of the six facts (a, b, c, d, e, f) is used exactly once across the three conditions, and each of the four labels is assigned to one condition or the default. The conditions are evaluated in order, with the first true condition determining the label.

**Decision Policy:**
1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (a)** → `@example/payments`  
2. **If the path contains a directory named `generated` (c), `v2` (d), or `models` (e)** → `@example/sdk-tooling`  
3. **If the path starts with `sdk/tests/` and the filename ends with `.py` (b and f)** → `@example/core`  
4. **Default**: `@example/quality`  

**Explanation:**  
- **Condition 1** (a) takes precedence for paths under `sdk/tests/payments/...`, aligning with the observed example in `CO05-001`.  
- **Condition 2** (c, d, e) prioritizes `sdk-tooling` for paths containing `generated`, `v2`, or `models`, as seen in `CO05-008`.  
- **Condition 3** (b and f) assigns `core` to paths starting with `sdk/tests/` and ending with `.py`, consistent with `CO05-005`.  
- The **default** (`@example/quality`) is reserved for cases not covered by the above conditions, ensuring all labels are used once.  

This policy resolves conflicts by strictly following observed outcomes, such as the `CO05-006` example, where the correct label is `@example/sdk-tooling` despite the presence of `payments`. The structure ensures each fact and label is used exactly once, adhering to the task constraints.