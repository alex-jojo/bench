---
name: state-prediction-q07-h06
description: |
  Applies color-specific card rearrangement rules based on position cases using a shared positioning handler.
---

### Skill: Card Rearrangement with Position Case Handling

**Purpose**  
Execute color-based card transformations using a shared position case handler for keys K1 (Blue), K2 (Red), and K3 (Green).

**When to Use**  
- When applying key-specific rearrangement rules after determining card position cases.  
- For split configurations (one card in first half, one in second half) as observed in trajectory H06.

**Inputs / Expected Context**  
- Current queue state (six distinct card IDs).  
- Target key (K1, K2, or K3) mapped to a color via inspection_colors.  
- Reuse of `color-position-case-handling` to determine position cases and apply transformations.

**Workflow**  
1. **Trigger Position Case Analysis**: Use `[reuse skill: color-position-case-handling | provides: case-based transformation]` to classify card positions as BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
2. **Apply Key-Specific Rules**:  
   - For **K1 (Blue)**: Move the right card (from second half) to the end of the first half.  
   - For **K2 (Red)** and **K3 (Green)**: Swap the two cards in split configurations.  
3. **Update Queue**: Modify the queue state based on the applied transformation.  

**Verification**  
- Confirm the case classification matches the observed card positions.  
- Validate the transformation aligns with the key-specific rules (e.g., K1's move, K2/K3's swap).  

**Constraints / Guardrails**  
- Assumes consistent behavior for split configurations as observed in trajectory H06.  
- Does not handle untested cases (e.g., BOTH_LEFT for K1) without additional evidence.  

**Output**  
- Updated queue state after applying color-specific rearrangement rules for the target key.
