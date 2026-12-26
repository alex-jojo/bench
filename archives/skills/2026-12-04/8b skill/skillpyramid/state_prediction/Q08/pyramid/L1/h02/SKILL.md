---
name: state-prediction-q08-h02
description: |
  Skill: Key Press Effects Based on Color Positioning with Reuse
---

### Skill: Key Press Effects Based on Color Positioning with Reuse

**Supported Rules:**
1. **K3 (Blue) - Split (Both Left/Right):** When the two blue cards are in split positions, pressing K3 triggers position-case detection and movement via the reusable skill.  
   - *Example:* In step 1, blue cards (B17 at pos2, B1 at pos6) were split. The reusable skill moved B1 to pos1 and B17 to pos3.  
2. **K3 (Blue) - Both Left:** When both blue cards are in the left half, pressing K3 triggers position-case detection and movement via the reusable skill.  
   - *Example:* In step 4, blue cards (B17 at pos1, B1 at pos3) were both left. The reusable skill moved B1 to pos3 and B17 to pos1 (no net change, but G64 was shifted).  

**Unresolved Cases:**  
- **K3 (Blue) - Both Left (No Change):** In step 4, pressing K3 resulted in no positional change for blue cards but affected other cards (e.g., G64). This suggests possible interactions with other keys or untested rules.  
- **K1 (Green) - Both Right:** Pressing K1 when green cards were both right (pos4 and 6) in step 2 moved them to pos5 and 6, indicating a leftward shift. However, the exact mechanism remains unclear.  

**Applicability:**  
- Use **K3 (Blue)** when blue cards are split or both left to trigger position-case detection and movement.  
- **K1 (Green)** and **K2 (Red)** effects require further observation to generalize.  

**Caveats:**  
- Unresolved cases (e.g., step 4) may involve indirect card swaps or untested rules.  
- The terminal reward (0) indicates the sequence failed to reach the goal, but individual steps (e.g., step 1) correctly applied rules.  

**Trajectory Reference:** H02 (steps 1–6).

## Workflow
1. **K3 (Blue) Handling:**  
   [reuse skill: detect-position-case-and-move | when: K3 pressed for Blue | provides: position-case detection and movement]  
   - Detects if blue cards are BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
   - Applies movement rules: BOTH_LEFT → move rightmost to right half; SPLIT → move rightmost to left half.  
2. **K1 (Green) Handling:**  
   - Follows task-specific rules (e.g., moving rightmost card left when both right).  
3. **K2 (Red) Handling:**  
   - Follows task-specific rules (e.g., swapping positions based on split cases).  

## Verification
- Confirm the movement aligns with the detected position case and key-color association.  
- Ensure the queue state reflects the applied rearrangement.  

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.  
- Movement rules for K1 (Green) and K2 (Red) are task-specific and not delegated to the reusable skill.  
- The reusable skill assumes task-specific movement logic for each color/key pair.  

## Output
- Updated queue state after applying position-case-specific movement for K3 (Blue) or task-specific rules for K1 (Green) and K2 (Red).
