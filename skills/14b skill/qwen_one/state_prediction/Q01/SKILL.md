

### Skill: Key Action Rules for Card Rearrangement

**Key Rules for Each Inspection:**

1. **K1 (Red):**
   - **BOTH_LEFT**: Swap the two red cards (positions 1-3).  
     *Example*: H02 Step 1: `["R44","G72","R61","B79","G61","B12"]` → `["R61","G72","R44","B79","G61","B12"]` (swap positions 1 and 3).  
   - **SPLIT**: Move the right red card to the front (position 1), and the left red card to position 2.  
     *Example*: H01 Step 1: `["R4","G3","B7","R8","G6","B2"]` → `["R8","R4","G3","B2","G6","B7"]` (R8 from position 4 → 1, R4 from 1 → 2).  
   - **BOTH_RIGHT**: Not observed in successful trajectories; likely moves the first red to the front (if needed).

2. **K2 (Blue):**
   - **BOTH_RIGHT**: Move the first blue card (position 4) to the front (position 1).  
     *Example*: H02 Step 3: `["R61","G72","R44","B79","B12","G61"]` → `["B79","R61","G72","R44","B12","G61"]`.  
   - **SPLIT**: Swap the two blue cards.  
     *Example*: H01 Step 1: `["R4","G3","B7","R8","G6","B2"]` → `["R4","G3","B2","R8","G6","B7"]` (swap B7 and B2).  
   - **BOTH_LEFT**: Move the second blue card (position 3) to the end (position 6).  
     *Example*: H07 Step 1: `["R13","B1","B40","G34","G89","R96"]` → `["R13","B1","G34","G89","R96","B40"]`.

3. **K3 (Green):**
   - **SPLIT**: Swap the two green cards.  
     *Example*: H01 Step 3: `["R8","R4","G3","B2","G6","B7"]` → `["R8","R4","G6","G3","B2","B7"]` (swap G3 and G6).  
   - **BOTH_RIGHT**: Move the first green card (position 4) to the front.  
     *Example*: H12 Step 1: `["B65","B89","R66","G8","G37","R28"]` → `["B65","B89","R66","G8","G37","R28"]` (no change, but likely a split case).  
   - **BOTH_LEFT**: Move the second green card (position 3) to the end.  
     *Example*: H16 Step 1: `["G67","B38","G43","R91","R92","B67"]` → `["B38","G43","R91","R92","B67","G67"]` (G67 from position 1 → 6).

**Unresolved Cases:**  
- **K1 (BOTH_RIGHT)**: No successful trajectory demonstrates this case.  
- **K3 (BOTH_RIGHT)**: Ambiguous in H12 (no change observed, may require further data).  

**Application:**  
Use these rules to predict card movements based on the inspected color's branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) and the key pressed. Prioritize observed cases and note unresolved ambiguities.