

### Skill for File Ownership Determination

**Rule:**  
Evaluate the path in the following order:  

1. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.**  
2. **If the path starts with `sdk/tests/`, assign to `@example/core`.**  
3. **If any directory component in the path is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.**  
4. **Otherwise, default to `@example/quality`.**  

**Supporting Trajectories:**  
- **H01, H09, H16:** Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments`.  
- **H07, H15, H19:** Paths in `sdk/tests/` are assigned to `@example/core`.  
- **H01, H03, H18:** Paths containing `generated`, `v2`, or `models` are assigned to `@example/sdk-tooling`.  
- **H14, H20:** Paths without matching conditions default to `@example/quality`.  

**Unresolved Alternatives:**  
- Paths in `sdk/src/orders/` or `sdk/tests/orders/` with `custom` directories (e.g., H05, H12) do not consistently align with the above rules. Further data may clarify whether `custom` directories imply `@example/payments` or another label.