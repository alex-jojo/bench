---
name: state-prediction-p02-h20
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1 (Button A, F, etc.)
**Rule:** [reuse skill: glyph-state-conditional-toggle | when: click on g1 | provides: conditional neighbor toggles based on pre-click value]  
**Evidence:**  
- Clicking A (value 1, g1) in state `000110000` toggled A (1→0) and D (0→1).  
**Application:**  
- Click a g1 cell. The shared logic will toggle self and cell below (if in bounds) when original value was 1.  

---

## Glyph g2 (Button C, D, E, etc.)
**Rule:** [reuse skill: glyph-state-conditional-toggle | when: click on g2 | provides: conditional neighbor toggles based on pre-click value]  
**Evidence:**  
- Clicking C (value 1, g2) in state `101010000` toggled C (1→0).  
- Clicking D (value 1, g2) in state `000110000` toggled D (1→0).  
**Unresolved Cases:**  
- No observed cases where a g2 cell with value 0 is clicked. The rule for 0-value clicks remains untested.  

---

## Glyph g3 (Button B, G, I, etc.)
**Rule:** [reuse skill: glyph-state-conditional-toggle | when: click on g3 | provides: conditional neighbor toggles based on pre-click value]  
**Evidence:**  
- Clicking G (value 1, g3) in state `101010110` toggled G (1→0) and H (1→0).  
- Clicking G (value 0, g3) in state `010110000` toggled G (0→1) and H (0→1).  
**Unresolved Cases:**  
- Clicking B (value 1, g3) in state `010010000` toggled B (1→0) and D (0→1). This contradicts the rightward toggle rule, suggesting a possible edge case or unobserved rule variant.  

---

## Summary
- **g1**: Toggle self and cell below (if in bounds) when value is 1 (via shared logic).  
- **g2**: Toggle self when value is 1; behavior for 0 untested (via shared logic).  
- **g3**: Toggle self and right neighbor when value is 1 (via shared logic); exception for B's click may indicate additional rules or edge cases.  

**Note:** The observed discrepancy in g3's behavior for B's click (toggling diagonally below-left) requires further data to resolve. Current rules are based on majority observed patterns.  

## Verification
- Confirm that the shared logic [reuse skill: glyph-state-conditional-toggle] is applied correctly for each glyph.  
- Ensure boundary clipping prevents out-of-bounds operations.  
- Verify no chained clicks are triggered by this operation.  

## Constraints / Guardrails
- Only applies to single-click operations.  
- Does not handle multi-step interactions or chained effects.  
- Requires explicit glyph-specific rules for neighbor effects (handled by the shared skill).  

## Output
Modified board state with:  
- Clicked cell toggled.  
- Potential neighbor toggles based on original value and glyph rules (via shared logic).  
- All changes applied simultaneously using original state.
