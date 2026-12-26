

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q05

### Application Procedure
1. **Identify the color** (B for K1, R for K2, G for K3) and the **position case** (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the cards.
2. **Apply the corresponding rule** based on the color and case, as specified below.
3. **Update the queue** according to the rule, ensuring the same action costs one press regardless of outcome.
4. **Check for terminal reward** (reward=1) after each press; if achieved, terminate the attempt. If budget is exhausted without reward, terminate.

---

### Supported Rules

#### **K1 (Blue)**
- **BOTH_LEFT**:  
  - **Rule**: No change.  
  - *Example*: Step 5 in H05 (B at positions 1 and 2) → no rearrangement.  
- **BOTH_RIGHT**:  
  - **Rule**: Move the **leftmost B** to position **1**, keeping the **rightmost B** in place.  
  - *Example*: H01 (B at 4 and 5) → B moves to 1; H06 (B at 5 and 6) → B moves to 1.  
- **SPLIT**:  
  - **Rule**: Move the **left B** to position **2**, and the **right B** to position **5**.  
  - *Example*: H06 (B at 1 and 4) → B moves to 2 and 5; H07 (B at 3 and 6) → B moves to 2 and 5.  
  - *Unresolved*: In H06 (B at 1 and 6), the right B moves to 6 (no change). This may indicate a secondary rule or exception, but no evidence confirms it.

#### **K2 (Red)**
- **BOTH_LEFT**:  
  - **Rule**: Move the **rightmost R** to the **right half** (positions 4–6), maintaining their order.  
  - *Example*: H05 (R at 1 and 3) → R moves to 4 and 5.  
- **BOTH_RIGHT**:  
  - **Rule**: Move the **leftmost R** to position **2**, keeping the **rightmost R** in place.  
  - *Example*: H01 (R at 4 and 6) → R moves to 2; H06 (R at 5 and 6) → R moves to 2.  
- **SPLIT**:  
  - **Rule**: Swap the **two R cards**.  
  - *Example*: H06 (R at 2 and 5) → R swaps to 5 and 2; H14 (R at 2 and 5) → R swaps to 5 and 2.  
  - *Unresolved*: H09 mistakenly claims K2 swaps G cards, which is an error. K2’s split rule applies only to R cards.

#### **K3 (Green)**
- **BOTH_LEFT**:  
  - **Rule**: Move the **rightmost G** to the **end of the queue** (position 6).  
  - *Example*: H05 (G at 1 and 2) → G moves to 6; H06 (G at 1 and 2) → G moves to 6.  
- **BOTH_RIGHT**:  
  - **Rule**: Move the **leftmost G** to position **1**, keeping the **rightmost G** in place.  
  - *Example*: H01 (G at 4 and 5) → G moves to 1; H06 (G at 4 and 5) → G moves to 1.  
- **SPLIT**:  
  - **Rule**: Move the **leftmost G** to position **1**, keeping the **rightmost G** in place.  
  - *Example*: H01 (G at 2 and 5) → G moves to 1; H06 (G at 2 and 5) → G moves to 1.  
  - *Unresolved*: In H06 (G at 1 and 4), the left G remains at 1, suggesting no change. This may indicate a secondary rule or exception, but no evidence confirms it.

---

### Unresolved Cases
1. **K1 (BOTH_LEFT)**:  
   - Conflicting evidence between H05 (no change) and H06 (right B moves to end).  
   - *Precedence*: H05’s step 5 shows no change, suggesting the default rule is no action for BOTH_LEFT.  
2. **K1 (SPLIT)**:  
   - In H06 (B at 1 and 6), the right B moves to 6 (no change). This may indicate a special case, but no rule confirms it.  
3. **K2 (BOTH_LEFT)**:  
   - H08 specifies moving R to positions 2 and 4, while H05 generalizes to moving R to the right half.  
   - *Precedence*: H05’s rule is broader, but H08’s specific example may apply when R is in positions 1–3.  
4. **K3 (SPLIT)**:  
   - In H06 (G at 1 and 4), the left G remains at 1. This may indicate a secondary rule, but no evidence confirms it.  

---

### Notes
- **Rules are derived from observed transitions** in the trajectory (e.g., H01–H20).  
- **Terminal reward (reward=1)** confirms the goal was achieved in some instances (e.g., H17), validating the rules for K1, K2, and K3.  
- **Unresolved cases** require further testing for full characterization.  
- **Conflicts** are resolved by prioritizing observed examples (e.g., H05’s step 5 for K1 BOTH_LEFT).  
```