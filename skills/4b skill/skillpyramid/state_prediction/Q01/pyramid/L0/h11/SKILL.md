---
name: state-prediction-q01-h11
description: |
  **Skill Output:**
---

**Skill Output:**  
When pressing a key, identify the two cards of the color assigned to the key. If both are in the **left half** (positions 1–3), **swap them**. If both are in the **right half** (positions 4–6), **swap them**. If split (one in each half):  
- **K1 (R)**: Move the left card to position 1 and the right card to position 3.  
- **K2 (B)**: Swap the two cards.  
- **K3 (G)**: Move the right card to the end of the queue.  

**Supported Rules:**  
- **K1 (R)**: Swaps cards in the same half (BOTH_LEFT/BOTH_RIGHT) and moves split cards to the left half (positions 1 and 3).  
- **K2 (B)**: Swaps split cards.  
- **K3 (G)**: Moves the right card to the end when split.  

**Unresolved Cases:**  
- **K1 (R)**: No evidence for BOTH_RIGHT behavior (e.g., if both cards are in the right half).  
- **K3 (G)**: No evidence for BOTH_RIGHT behavior (e.g., if both cards are in the right half).  

**Evidence from Trajectory H11:**  
- **K1 (R)**: Split cards (positions 2 and 5) → moved to positions 1 and 3. Both in left half (positions 1 and 3) → swapped.  
- **K2 (B)**: Split cards (positions 3 and 6) → swapped.  
- **K3 (G)**: Split cards (positions 2 and 5) → right card moved to end.  

**Citations:**  
- Step 1 (K2): Split → swapped.  
- Step 2 (K1): Split → moved to left half.  
- Step 3 (K1): Both in left half → swapped.  
- Step 4 (K3): Split → right card moved to end.  
- Step 5 (K1): Both in left half → swapped.  

**Terminal Reward:** 0 (goal not reached within budget).
