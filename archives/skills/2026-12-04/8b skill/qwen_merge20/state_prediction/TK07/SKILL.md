

```markdown
# Valve Effect Rules for Tank Level Adjustments

## Application Procedure
1. **Determine the comparison state** (HIGH, EQUAL, LOW) between the tanks assigned to the opened valve (V1: A & B; V2: B & C; V3: C & D).
2. **Apply the corresponding rule** from the conditional rules below based on the comparison state.
3. **Simultaneously update all tanks** as specified in the rule, ensuring no tank's level drops below zero (set to zero if necessary).

## Conditional Rules
### Valve V1 (A and B)
- **HIGH (A > B):**  
  - B decreases by 1.  
  - C increases by 1.  
- **EQUAL (A = B):**  
  - A and B increase by 1.  
  - C and D decrease by 1.  
- **LOW (A < B):**  
  - B decreases by 1.  
  - C increases by 1.  
  *(Note: Some sources suggest A increases by 1, but this is unresolved.)*

### Valve V2 (B and C)
- **EQUAL (B = C):**  
  - A decreases by 1.  
  - D increases by 1.  
- **HIGH (B > C):**  
  - C decreases by 1.  
- **LOW (B < C):**  
  - B increases by 1.  
  - C decreases by 1.  
  *(Note: Some sources suggest A decreases by 1, but this is unresolved.)*

### Valve V3 (C and D)
- **LOW (C < D):**  
  - B decreases by 1.  
- **EQUAL (C = D):**  
  - C increases by 1.  
- **HIGH (C > D):**  
  - C increases by 1.  
  *(Note: Some sources suggest D increases by 1, but this is unresolved.)*

## Unresolved Cases
- **V1 EQUAL (A = B):**  
  - Conflicting rules: Some sources suggest A and B increase, others suggest no change.  
- **V1 LOW (A < B):**  
  - Conflicting rules: Some sources suggest B decreases, others suggest A increases.  
- **V2 HIGH (B > C):**  
  - Conflicting rules: Some sources suggest C decreases, others suggest no change.  
- **V2 EQUAL (B = C):**  
  - Conflicting rules: Some sources suggest A and D change, others suggest no change.  
- **V3 HIGH (C > D):**  
  - Conflicting rules: Some sources suggest C increases, others suggest D increases.  
- **V3 LOW (C < D):**  
  - Conflicting rules: Some sources suggest B decreases, others suggest no change.  

## Notes
- **Simultaneous Updates:** All tank level changes occur at the same time.  
- **Zero Clamping:** If a tank's level drops below zero after adjustment, it is set to zero.  
- **Unresolved Cases:** Rules for untested scenarios may vary. Further experimentation is required to validate outcomes.
```