

```markdown
# Water Valve Rule Skill

## Rules for Valve Effects
For each valve and comparison case, apply the following delta vectors to all four tanks [A, B, C, D]:

### V1 (A & B)
- **HIGH (A > B):** A-1, B+1, C=0, D=0
- **EQUAL (A = B):** A-1, B+1, C=0, D=0
- **LOW (A < B):** A+1, B-1, C=0, D=0

### V2 (B & C)
- **HIGH (B > C):** D-1, B=0, C=0, A=0
- **EQUAL (B = C):** B-1, D+1, C=0, A=0
- **LOW (B < C):** B-1, D+1, C=0, A=0

### V3 (C & D)
- **HIGH (C > D):** B-1, C-1, D=0, A=0
- **EQUAL (C = D):** B-1, C+1, D-1, A=0
- **LOW (C < D):** C-1, D+1, B=0, A=0

## Application Steps
1. **Identify Valve**: Determine which valve is opened.
2. **Compare Tanks**: Check the pair of tanks connected to the valve.
3. **Apply Delta**: Use the corresponding delta vector for the comparison case.
4. **Update Levels**: Apply changes simultaneously to all tanks, clamping to zero if negative.

## Notes
- All changes occur simultaneously.
- The skill is derived from observed patterns in the trajectories, focusing on consistent delta vectors for each valve and comparison case.
- Unresolved cases (e.g., missing HIGH examples for V1) are noted, but the provided rules align with available data.
```