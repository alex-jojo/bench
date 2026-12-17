

### Skill: Valve Delta Rules for Tank Level Changes

**Rules for Each Valve and Comparison Case:**

1. **Valve V1 (A & B):**
   - **HIGH (A > B):** `[+1, 0, +1, 0]`  
     *Example: H01 (A=8→9, B=4→4, C=2→3, D=3→3)*
   - **EQUAL (A = B):** `[0, +1, 0, 0]`  
     *Example: H02 (A=8→8, B=8→9, C=7→7, D=2→2)*
   - **LOW (B > A):** `[0, -1, 0, 0]`  
     *Inferred from symmetry; untested in provided data*

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** `[0, +1, -1, 0]`  
     *Inferred from symmetry; untested in provided data*
   - **EQUAL (B = C):** `[0, 0, +1, 0]`  
     *Example: H03 (B=6→6, C=6→7, A=5→5, D=3→3)*
   - **LOW (C > B):** `[0, -1, +1, 0]`  
     *Example: H17 (B=3→2, C=6→7, A=6→6, D=4→4)*

3. **Valve V3 (C & D):**
   - **HIGH (C > D):** `[+1, 0, +1, -1]`  
     *Inferred from symmetry; untested in provided data*
   - **EQUAL (C = D):** `[0, 0, 0, +1]`  
     *Example: H02 (C=7→7, D=2→2; later step: D=2→3)*
   - **LOW (D > C):** `[-1, 0, -1, +1]`  
     *Example: H14 (C=7→6, D=10→11, A=9→8, B=10→10)*

---

**Applicability and Notes:**
- **Validated Cases:** Rules for `EQUAL` and `LOW` for all valves are supported by observed trajectories (e.g., H01, H03, H14).
- **Inferred Cases:** `HIGH` rules for all valves are inferred via symmetry (e.g., V1 HIGH → A and C increase, V3 HIGH → C and D adjust oppositely).
- **Unresolved Cases:** `HIGH` for V2 and V3 are not explicitly tested in the provided data but follow logical symmetry.
- **Key Constraint:** All changes are applied simultaneously to all four tanks, with values clamped to ≥0. 

**Usage:** For any valve and comparison case, apply the corresponding delta vector to all four tanks. For example, if V1 is opened with `HIGH`, add `[1, 0, 1, 0]` to the current levels.