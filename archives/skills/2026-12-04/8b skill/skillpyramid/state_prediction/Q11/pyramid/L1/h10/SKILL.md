---
name: state-prediction-q11-h10
description: |
  Skill: Delegate card rearrangement logic to color-position-swap for key-driven positional adjustments
---

### Skill: Key-Driven Positional Rearrangement

**Purpose**  
Delegate card movement logic to the color-position-swap skill based on key mappings and position states.

**When to Use**  
- When the key (K1/R, K2/G, K3/B) has two cards in the queue.  
- When the cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT states relative to the queue halves.  

**Inputs / Expected Context**  
- The queue of six distinct cards with IDs.  
- The color assigned to the key (K1/R, K2/G, K3/B).  
- The current positions of both cards of the assigned color.  

**Workflow**  
1. **For K2 (G) in SPLIT state**:  
   ```text
   [reuse skill: color-position-swap | when: K2 (G) in SPLIT state | provides: move right G to left half]
   ```  
2. **For K3 (B) in SPLIT state**:  
   ```text
   [reuse skill: color-position-swap | when: K3 (B) in SPLIT state | provides: move right B to left half]
   ```  
3. **For K1 (R) in BOTH_LEFT state**:  
   ```text
   [reuse skill: color-position-swap | when: K1 (R) in BOTH_LEFT state | provides: move both R to right half]
   ```  
4. **For K3 (B) in BOTH_RIGHT state**:  
   ```text
   [reuse skill: color-position-swap | when: K3 (B) in BOTH_RIGHT state | provides: move both B to left half]
   ```  

**Applicability**  
- Use these triggers for observed cases (K2/SPLIT, K3/SPLIT, K1/BOTH_LEFT, K3/BOTH_RIGHT).  
- Avoid untested scenarios (K1/BOTH_RIGHT, K3/BOTH_LEFT).  

**Citations**  
- Trajectory H10: Steps 1–5 validate SPLIT and BOTH_LEFT cases for K2, K1, and K3.  
- Terminal reward 0 indicates rules may not achieve the goal, but intermediate steps provide evidence.
