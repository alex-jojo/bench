

**Skill:**

- **If** the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, **assign to `@example/payments`** (condition a).  
- **Else if** the path contains `custom` in any directory, **assign to `@example/payments`**.  
- **Else if** the path contains `generated` or `models` in any directory, **assign to `@example/quality`**.  
- **Else if** the path starts with `sdk/tests/`, **assign to `@example/core`**.  
- **Default to `@example/sdk-tooling`**.  

**Unresolved Alternatives:**  
- The presence of `custom` and `models` together (e.g., H14) may conflict with the rule prioritizing `custom` over `models`.  
- Paths under `sdk/src/` with `generated` or `models` (e.g., H18) are labeled `@example/core` despite the `models` condition, suggesting exceptions exist.  

**Supporting Trajectories:**  
- H01, H06, H09, H17, H19: Confirmed by condition a.  
- H05, H12, H16: Confirmed by `custom` presence.  
- H14: Confirmed by `models` condition.  
- H07, H15, H18: Confirmed by `sdk/tests/` and `generated/models`.