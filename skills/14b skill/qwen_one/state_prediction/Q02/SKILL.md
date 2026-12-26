

### Skill for Instance Q02

**Key Rules:**

- **K1 (Blue):**  
  - **BOTH_LEFT**: Swap the two green cards (K2's color).  
    *Example*: H01 Step 1: Blue cards in positions 1 and 3 → Green cards G79 and G68 are swapped.  
  - **BOTH_RIGHT**: Swap the two red cards (K3's color).  
    *Example*: H17 Step 6: Blue cards in positions 5 and 6 → Red cards G68 and G79 are swapped.  
  - **SPLIT**: Move the left blue card to position 4 and the right blue card to position 5.  
    *Example*: H02 Step 2: Blue cards in positions 2 and 3 → After press, blue cards in positions 3 and 5.  

- **K2 (Green):**  
  - **BOTH_LEFT**: Move the second green card to position 6.  
    *Example*: H02 Step 1: Green cards in positions 1 and 2 → After press, green cards in positions 1 and 6.  
  - **BOTH_RIGHT**: Move the first green card to position 1.  
    *Example*: H17 Step 6: Green cards in positions 5 and 6 → After press, green cards in positions 1 and 6.  
  - **SPLIT**: Move the right green card to position 3.  
    *Example*: H02 Step 4: Green cards in positions 2 and 6 → After press, green cards in positions 2 and 3.  

- **K3 (Red):**  
  - **BOTH_LEFT**: Move the two red cards to positions 3 and 4.  
    *Example*: H03 Step 2: Red cards in positions 1 and 3 → After press, red cards in positions 3 and 4.  
  - **BOTH_RIGHT**: Move the two red cards to positions 4 and 5.  
    *Example*: H13 Step 2: Red cards in positions 4 and 6 → After press, red cards in positions 4 and 5.  
  - **SPLIT**: Move the left red card to position 4 and the right red card to position 5.  
    *Example*: H07 Step 3: Red cards in positions 1 and 6 → After press, red cards in positions 4 and 5.  

**Unresolved Cases:**  
- Some transitions (e.g., K1 in SPLIT with blue cards in positions 3 and 5) show inconsistent behavior across trajectories. Further analysis is needed to confirm if these are exceptions or edge cases.  

**Supported by:**  
- H01, H02, H03, H07, H13, H17.  

**Note:** These rules apply when the inspected color's cards are in the specified branch (BOTH_LEFT, BOTH_RIGHT, SPLIT). The same key and branch always use the same rearrangement rule.