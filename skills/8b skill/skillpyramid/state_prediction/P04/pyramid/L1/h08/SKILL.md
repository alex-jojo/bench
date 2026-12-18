---
name: state-prediction-p04-h08
description: |
  Skill for Instance P04 with flipped cell operations using shared flip-cell-value
---

# Skill for Instance P04

## Glyph Transition Rules

### g1 (Buttons: D, G, I)
**Rule**: [reuse skill: flip-cell-value | when: g1 click | provides: cell flip]  
**Evidence**:  
- Clicking **G** (initial value 0) → toggles to 1.  
- Clicking **I** (initial value 1) → toggles to 0.  
- No neighbor changes observed in this trajectory.  

**Application**:  
- The flip operation is delegated to the canonical `flip-cell-value` skill.  
- Neighbor effects are not observed here, but rules may involve neighbors in other scenarios.  

---

### g2 (Buttons: B, F, H)
**Rule**: [reuse skill: flip-cell-value | when: g2 click | provides: cell flip]  
**Evidence**:  
- Clicking **B** (initial value 1) → toggles to 0.  
- No other g2 clicks in this trajectory.  

**Application**:  
- Similar to g1, clicking a g2 cell flips its value via the `flip-cell-value` skill.  
- Neighbor interactions may exist but are not demonstrated here.  

---

### g3 (Buttons: A, C, E)
**Rule**: [reuse skill: flip-cell-value | when: g3 click | provides: cell flip]  
**Evidence**:  
- Clicking **E** (initial value 1) → toggles to 0.  
- Clicking **E** again (value 0) → toggles to 1.  

**Application**:  
- g3 behaves identically to g1 and g2 via the `flip-cell-value` skill.  
- Neighbor effects are not observed, but rules may vary in other contexts.  

---

## Unresolved Cases
- **Neighbor Interactions**: The problem states that the effect depends on the clicked cell's value and neighbors, but this trajectory does not show any neighbor changes. Rules involving neighbors may apply in other scenarios.  
- **Boundary Conditions**: No clicks on edge or corner cells (e.g., D, G, I) with neighbor interactions are observed.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Trigger Flip**: Use [reuse skill: flip-cell-value | when: glyph click | provides: cell flip] to toggle the clicked cell's value.  
3. **Neighbor Rules**: If neighbors change, apply rules based on the clicked cell's original value and neighbor states (not demonstrated here).  

**Note**: This skill delegates cell flipping to the canonical `flip-cell-value` skill. Neighbor rules require further observations to confirm.
