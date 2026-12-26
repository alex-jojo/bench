# Glyph Click State Prediction for P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for 3x3 glyph-based puzzles where clicking a cell toggles its value and potentially affects neighbors based on pre-click value and glyph type.

## Possible Strategies
Apply glyph-specific transition rules identified in retrieved skills, using value-dependent toggling patterns. For g1 with value 1, toggle itself and specific neighbors (right/down), clipping at board boundaries.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: General rule for g1 toggling itself and right/down neighbors when value is 1
- **value-dependent-neighbor-toggle-schema**: High-level framework for value-dependent neighbor toggling
- **state-prediction-p03-h08**: Specific observation of g1 toggling itself, right, and down when value is 1
- **state-prediction-p03-h15**: Confirmed g1 toggles itself, right, and down when value is 1

## Execution Checklist
1. **Verify clicked cell**: Button H (row 3, column 2) with value 1
2. **Apply g1 rule for value 1**: Toggle clicked cell (H) and its right/down neighbors
   - Right neighbor: I (column 3, row 3)
   - Down neighbor: Out of bounds (row 4)
3. **Clip at board boundaries**: Only toggle H and I
4. **Apply changes simultaneously** using original board state:
   - Original: H=1, I=0
   - After toggle: H=0, I=1
5. **Generate final state string**: 110010101

## Cautions
- Rules apply independently of the goal and remaining clicks
- Neighbor effects are value-dependent and glyph-specific
- Do not assume neighbor effects for untested cases (e.g., g1 on 0, g2 on 0)
- Boundary clipping must be explicitly enforced

Current observations and environment feedback always override this skill.