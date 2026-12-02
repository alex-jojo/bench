---
name: state-prediction-q11-h09
description: |
  Skill: Color-Swap Rearrangement
---

### Skill: Color-Swap Rearrangement  
When a key is pressed, the two cards of the color associated with the key are swapped with the card immediately before them, depending on their initial positions:  
- **BOTH_LEFT**: If both cards are in the left half (positions 1–3), swap them with the card before them (moving them left).  
- **BOTH_RIGHT**: If both cards are in the right half (positions 4–6), swap them with the card before them (moving them left).  
- **SPLIT**: If one card is in the left half and one in the right, swap the left card with the card before it and the right card with the card before it.  

---

### Observed Rules:  
1. **K2 (Green)**:  
   - **BOTH_RIGHT**: Swapped Green cards left (e.g., positions 4–6 → 3–5).  
   - **BOTH_LEFT**: Swapped Green cards left (e.g., positions 1–3 → 2–3).  
   - **SPLIT**: Swapped left Green card left (e.g., position 2 → 1).  

2. **K3 (Blue)**:  
   - **SPLIT**: Swapped left Blue card left (e.g., position 1 → 1, position 4 → 3).  
   - **BOTH_RIGHT**: Swapped Blue cards left (e.g., positions 4–6 → 4–5).  

3. **K1 (Red)**:  
   - **SPLIT**: Swapped left Red card left (e.g., position 2 → 1).  
   - **BOTH_LEFT**: Swapped Red cards left (e.g., positions 1–3 → 2–3).  

---

### Unresolved Cases:  
- **K1 (Red)**: In trajectory step 5, the Red cards were in SPLIT (positions 2 and 6). Pressing K1 did not move them, but other cards shifted. This suggests an alternative rule (e.g., swapping only the left card) or a non-strict rule for SPLIT.  
- **K3 (Blue)**: In trajectory step 3, the Blue cards were in SPLIT (positions 3 and 5), and pressing K3 moved them to positions 3 and 4. This contradicts the "swap with card before" rule for SPLIT.  

---

### Evidence:  
- **Trajectory H09**: The goal was achieved by applying the above rules consistently.  
- **Terminal Reward**: Confirms the sequence of key presses led to the goal state.  
- **Failed Episodes**: Not present in this case, but transitions in failed episodes would be analyzed similarly.  

This skill is supported by the observed steps but requires further testing to resolve ambiguities in SPLIT cases.
