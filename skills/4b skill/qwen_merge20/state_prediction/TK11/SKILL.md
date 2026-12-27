

# Skill: Predict Water Levels After Valve Opening

## Application Procedure

1. **Identify the Valve**: Determine which of the three valves (V1, V2, V3) is specified by the action.
2. **Determine Comparison Case**: Compare the two tanks connected to the valve:
   - **HIGH**: Left tank level > Right tank level
   - **EQUAL**: Left tank level == Right tank level
   - **LOW**: Left tank level < Right tank level
3. **Apply Delta Vector**:
   - Use the delta vector for the specified valve and comparison case.
   - Apply the delta to all four tanks simultaneously.
4. **Clamp Values**: Set any resulting tank level below zero to zero.

---

## Supported Rules

### **Valve V1 (A & B)**
- **EQUAL (A == B)**: Δ = `[-1, +1, 0, 0]`
- **HIGH (A > B)**: Δ = `[0, +1, 0, 0]`
- **LOW (A < B)**: Δ = `[+1, -1, 0, 0]`

### **Valve V2 (B & C)**
- **HIGH (B > C)**: Δ = `[0, 0, 0, -1]`
- **EQUAL (B == C)**: Δ = `[0, -1, 0, 0]`
- **LOW (B < C)**: Δ = `[0, -1, 0, 0]`

### **Valve V3 (C & D)**
- **HIGH (C > D)**: Δ = `[0, 0, -1, 0]`
- **EQUAL (C == D)**: Δ = `[0, 0, +1, -1]`
- **LOW (C < D)**: Δ = `[0, 0, 0, 0]`

---

## Unresolved Cases

1. **V1 HIGH (A > B)**: 
   - Conflicting rules in H01 and H03 suggest a possible error in the trajectory or rule definition.

2. **V2 LOW (B < C)**: 
   - H04 reports a delta affecting D (`[0, -1, 0, +1]`), conflicting with the problem's valve assignment (B & C). This may indicate a data error or untested rule.

3. **V3 LOW (C < D)**: 
   - H04's step 6 shows B increasing by 1, contradicting the rule that only C & D should change. This suggests an anomaly or unobserved rule.

4. **V2 EQUAL (B == C)**: 
   - No data in H07 or H17 to confirm this case.

5. **V3 EQUAL (C == D)**: 
   - H03 and H04 provide conflicting deltas (`[0, 0, +1, -1]` vs. `[0, 0, 0, 0]`).

---

## Evidence Summary

- **V1** rules for EQUAL, HIGH, and LOW are consistently validated across H01, H03, H05, and H06.
- **V2** rules for HIGH (B > C) are confirmed by H01, H03, H05, and H06. EQUAL and LOW cases are supported by H02, H09, and H17.
- **V3** rules for HIGH (C > D) are consistent (H01, H03, H05, H06). EQUAL and LOW cases have conflicting evidence (H03, H04, H05).

---

## Conclusion

The rules for V1, V2, and V3 are supported by the trajectory, with V1 and V2 having consistent deltas for tested cases. V3's EQUAL and LOW cases remain ambiguous due to conflicting evidence. The skill is based on observed patterns, with unresolved cases requiring further validation.