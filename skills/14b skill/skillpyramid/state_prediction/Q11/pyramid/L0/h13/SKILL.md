---
name: state-prediction-q11-h13
description: |
  Skill: Rearrangement Rules for Key Presses
---

### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**

1. **K1 (Red) - SPLIT Branch**  
   - *Condition*: Two red cards are in different halves (one in positions 1-3, one in 4-6).  
   - *Action*: Rotate the first three positions **left by one** (positions 1→2, 2→3, 3→1).  
   - *Evidence*: Trajectory H13, steps 2 and 4.  

2. **K2 (Green) - SPLIT Branch**  
   - *Condition*: Two green cards are in different halves (e.g., positions 3 and 5).  
   - *Action*: Swap positions **4 and 6**.  
   - *Evidence*: Trajectory H13, step 3.  

3. **K3 (Blue) - BOTH_RIGHT Branch**  
   - *Condition*: Both blue cards are in positions 4-6.  
   - *Action*: Swap positions **3 and 6**.  
   - *Evidence*: Trajectory H13, step 1.  

**Unresolved Cases:**  
- No observations for **K1** when red cards are in **BOTH_LEFT** or **BOTH_RIGHT**.  
- No observations for **K2** when green cards are in **BOTH_LEFT** or **BOTH_RIGHT**.  
- No observations for **K3** when blue cards are in **BOTH_LEFT** or **SPLIT**.  

**Application:**  
Before pressing a key, identify the two cards of the inspected color. Use the corresponding rule based on their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT). Apply the action to the queue, preserving unobserved cases for further testing.  

**Trajectory Reference:**  
- Trajectory H13 demonstrates all three supported rules.
