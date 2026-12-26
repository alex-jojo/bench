

### Skill for Instance Q09

**Key Rules:**

- **K1 (Red):**
  - **SPLIT**: When both red cards are in positions 1–3 and 4–6, move the left red to position 1 and the right red to position 3. (Example: H01)
  - **BOTH_LEFT**: Move the right red card to the end of the queue. (Example: H12)
  - **BOTH_RIGHT**: Swap the two red cards to positions 3 and 5. (Example: H03)

- **K2 (Blue):**
  - **SPLIT**: Move the left blue card to position 5 and the right blue card to position 4. (Example: H02)
  - **BOTH_LEFT**: Swap the two blue cards to positions 1 and 2. (Example: H18)
  - **BOTH_RIGHT**: Move the left blue card to position 3 and the right blue card to position 4. (Example: H05)

- **K3 (Green):**
  - **SPLIT**: Move the right green card to position 6 and the left green card to position 3. (Example: H12)
  - **BOTH_LEFT**: Swap the two green cards to positions 1 and 2. (Example: H19)
  - **BOTH_RIGHT**: Move the left green card to position 3 and the right green card to position 4. (Example: H13)

**Unresolved Cases:**  
- K1's **BOTH_LEFT** and **BOTH_RIGHT** rules are less consistent across trajectories. For example, H12's K1 action on **BOTH_LEFT** moves one red to the end, while H03's K1 action on **BOTH_RIGHT** swaps reds to positions 3 and 5. Further evidence is needed to confirm these patterns.  
- K2's **SPLIT** rule appears to vary in some trajectories, requiring more analysis.  

**Citations:**  
- H01, H02, H03, H12, H13, H18, H19.