

**Decision Policy:**  
The label is determined by the following ordered conditions, using each public fact exactly once:  

1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (fact a), assign to `@example/payments`.**  
2. **If the path starts with `sdk/tests/` (fact b) AND contains a directory named `generated` at any depth (fact c), assign to `@example/core`.**  
3. **If the path contains a directory named `v2` (fact d) OR `models` (fact e) at any depth, assign to `@example/core`.**  
4. **Default to `@example/sdk-tooling` if the filename ends with `.py` (fact f) and none of the above conditions apply.**  

**Label Assignments:**  
- `@example/payments` (condition 1)  
- `@example/core` (conditions 2 and 3)  
- `@example/sdk-tooling` (default)  
- `@example/quality` is not explicitly used in this policy, as all training examples align with the above conditions.  

**Uncertainty:**  
- The absence of `@example/quality` in the policy may conflict with unobserved cases where none of the conditions apply (e.g., paths without `payments`, `generated`, `v2`, `models`, or `.py` files). However, no training examples explicitly require `@example/quality` under the current facts.  

**Validation Against Training Data:**  
- **CO12-005:** Paths with `generated` (fact c) in `sdk/tests/` are assigned to `@example/core` (condition 2).  
- **CO12-008:** `.py` files not in `payments` or `generated` are assigned to `@example/sdk-tooling` (default).  
- **CO12-007:** Paths under `sdk/src/payments` (fact a) are assigned to `@example/payments` (condition 1).  
- **CO12-002:** Paths with `v2` (fact d) or `models` (fact e) are assigned to `@example/core` (condition 3).  

This policy adheres to the public task structure and uses all six facts exactly once.