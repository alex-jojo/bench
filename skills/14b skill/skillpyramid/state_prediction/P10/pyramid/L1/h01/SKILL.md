---
name: state-prediction-p10-h01
description: |
  Provisional Skill for Instance P10
---

# Provisional Skill for Instance P10

## Purpose
Document observed transition rules for glyphs g1, g2, g3 on Instance P10 based on partial trajectory data.

## When to Use
For analyzing partial click trajectories on Instance P10 to infer potential transition rules for unobserved glyph behaviors.

## Inputs / Expected Context
- Partial click trajectory data
- Board state observations before and after clicks
- Glyph-specific click patterns

## Workflow
1. Analyze click observations for each glyph type (g1, g2, g3)
2. Identify patterns in cell value changes (0↔1) and neighbor effects
3. For g2 and g3, apply the shared toggle operation via [reuse skill: toggle-cell-value | when: any cell click | provides: toggle self value]
4. Document uncertainty for unobserved behaviors (e.g., g1 rules, neighbor effects)

## Verification
Cross-check inferred rules against observed click outcomes for consistency.

## Constraints / Guardrails
- Only applies to Instance P10
- Does not assume neighbor effects for unobserved cases
- Cannot confirm rules for glyphs with no click data (g1)

## Output
Documented transition rules with explicit reuse of [toggle-cell-value] for g2/g3 toggles

---

## Glyph g1 (Buttons B, D, H)
**Observations**: No clicks on g1 buttons (B, D, H) are recorded in the trajectory.  
**Conclusion**: Insufficient evidence to determine the transition rule for g1. The rule remains **untested** and could involve toggling, neighbor effects, or other behaviors not observed here.

---

## Glyph g2 (Buttons E, F, G)
**Observations**:
- **Step 3**: Clicking E (value 1) → toggles E to 0. No other cells change.
- **Step 5**: Clicking F (value 1) → toggles F to 0. No other cells change.

**Rule**: Clicking a g2 cell triggers the base toggle operation defined in [reuse skill: toggle-cell-value | when: any cell click | provides: toggle self value].  
**Application**: When a g2 cell is clicked, its value is flipped via the shared toggle operation.  
**Uncertainty**: The rule is inferred from two instances where the cell was 1. If a g2 cell were clicked when its value was 0, neighbor effects (if any) would need further observation to confirm.

---

## Glyph g3 (Buttons A, C, I)
**Observations**:
- **Step 1**: Clicking I (value 1) → toggles I to 0. No other cells change.
- **Step 2**: Clicking I (value 0) → toggles I to 1. No other cells change.
- **Step 4**: Clicking I (value 1) → toggles I to 0. No other cells change.

**Rule**: Clicking a g3 cell triggers the base toggle operation defined in [reuse skill: toggle-cell-value | when: any cell click | provides: toggle self value].  
**Application**: When a g3 cell is clicked, its value is flipped via the shared toggle operation.  
**Uncertainty**: The rule is inferred from toggling a 1 to 0 and vice versa. Neighbor effects (if any) are not observed in this trajectory and remain **untested**.

---

## Summary
- **g1**: No evidence; rule unknown.
- **g2**: Toggles cell value via [reuse skill: toggle-cell-value].
- **g3**: Toggles cell value via [reuse skill: toggle-cell-value].
- **Unresolved Cases**: Neighbor effects for g2/g3 are untested; further data would be needed to confirm or rule them out.
