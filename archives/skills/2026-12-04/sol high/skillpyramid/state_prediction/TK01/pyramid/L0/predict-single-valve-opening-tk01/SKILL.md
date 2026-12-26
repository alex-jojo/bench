---
name: predict-single-valve-opening-tk01
description: |
  Predict all four tank levels after one valve opening in TK01 using the nine transition rules established by trajectories H01–H20.
---

# Predict One Valve Opening in TK01

## Purpose
Predict the next state by selecting the fixed change vector for the specified valve and its comparison case, then applying the zero floor.

## When to Use
Use for a TK01 state-prediction task in which exactly one specified valve opens once.

## Inputs / Expected Context
- `before`: four nonnegative integer levels in `[A, B, C, D]` order, with no upper limit.
- `action`: the valve to open (`V1`, `V2`, or `V3`). The other valves remain inactive.

## Workflow
1. Compare the selected valve’s ordered pair in `before`: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Choose **HIGH** if left > right, **EQUAL** if left = right, or **LOW** if left < right.
2. Look up the matching raw change vector below. All vectors are in `[A, B, C, D]` order. Trajectory references use 1-based step numbers; partial observations corroborate the entries but do not determine every component on their own.

   **V1**
   - **HIGH** → `[+1, 0, +1, 0]`. Evidence: H01 steps 1, 4; H02 steps 4, 6; H03 step 6; H04 steps 1, 5; H13 steps 3, 6; H15 step 3; H16 steps 1, 3; H17 steps 2–4; H19 steps 5, 7; H20 step 3. Partial: H08 step 5, H15 step 8, H18 steps 5–6.
   - **EQUAL** → `[0, +1, 0, 0]`. Evidence: H02 step 1; H03 step 3; H05 step 3; H06 step 3; H07 step 2; H09 step 2; H10 step 2; H11 step 2.
   - **LOW** → `[-1, +1, -1, 0]`. Evidence: H06 step 5; H07 steps 4, 6; H09 step 3; H10 step 3; H11 step 3; H12 steps 3–4.

   **V2**
   - **HIGH** → `[0, +1, 0, +1]`. Evidence: H01 steps 2, 5; H09 steps 4, 6; H11 steps 4–5; H13 steps 2, 5; H14 steps 2–7. Partial: H10 steps 5–6.
   - **EQUAL** → `[0, 0, +1, 0]`. Evidence: H03 step 1; H05 step 1; H06 steps 1, 4; H07 steps 1, 3; H08 step 2; H18 step 1; H19 step 1. Partial: H12 step 5.
   - **LOW** → `[0, -1, +1, -1]`. Evidence: H02 step 5; H03 step 4; H04 step 4; H05 steps 2, 4; H08 steps 3–4; H12 step 2; H15 steps 2, 4, 5, 7; H16 steps 2, 4; H17 steps 1, 5; H18 steps 3–4; H19 steps 2, 4; H20 steps 1, 6.

   **V3**
   - **HIGH** → `[+1, 0, +1, 0]`. Evidence: H02 steps 2–3; H03 steps 2, 5; H05 steps 5–6; H07 step 5; H15 step 6; H18 step 2; H19 steps 3, 6; H20 steps 2, 4, 5, 7, 8. Partial: H08 step 6.
   - **EQUAL** → `[0, 0, 0, +1]`. Evidence: H04 steps 2, 6; H06 step 2; H09 step 1; H10 step 1; H11 step 1; H12 step 1; H15 step 1. Partial: H12 step 6.
   - **LOW** → `[-1, 0, -1, +1]`. Evidence: H01 steps 3, 6; H04 step 3; H06 step 6; H08 step 1; H09 step 5; H10 step 4; H11 step 6; H13 steps 1, 4; H14 step 1.

3. Add the selected vector once and simultaneously: `after[i] = max(0, before[i] + change[i])` for each tank. Do not apply either inactive valve’s rule or reclassify after updating the levels.

## Verification
- Check that the comparison used the selected valve and the original levels. Then check all four coordinates against the selected vector and the zero floor.
- A positive starting level exposes the raw change: `1 → 0` proves a decrement. But `0 → 0` permits either `-1` or `0`, not `+1`. The merged evidence resolves these ambiguities:
  - **V1 HIGH:** B stays at zero in H08 step 5 and H15 step 8; D stays at zero in H18 steps 5–6. H02 steps 4 and 6 show both tanks unchanged from positive levels, fixing both changes at `0`. H15 step 3 independently confirms B’s change.
  - **V3 HIGH:** B stays at zero in H08 step 6. H02 steps 2–3 show B unchanged at 9, fixing its change at `0`.
  - **V2 HIGH:** C stays at zero in H10 steps 5–6. H11 steps 4–5 show C unchanged at 1, fixing its change at `0`.
  - **V2 EQUAL:** A stays at zero in H12 step 5. H03 step 1 shows `[5,6,6,3] → [5,6,7,3]`, fixing A’s change at `0`.
  - **V3 EQUAL:** A stays at zero in H12 step 6. H12 step 1 shows A unchanged from a positive level, fixing its change at `0`.

## Constraints / Guardrails
- These vectors are fixed for TK01 only. Do not infer a case from symmetry or from matching vectors in other cases. Equality is not a no-op: each EQUAL rule raises the right-hand tank by one.
- The assigned pair selects the case; it does not restrict which tanks can change. A tie for an inactive valve is not evidence about that valve’s EQUAL case. For example, H20 starts with A = B but opens V2.
- Use recorded transitions from both successful and budget-exhausted attempts. Reward `1` reports goal attainment; reward `0` reports budget exhaustion, not invalid transitions or an unreachable goal. The before/action/after observations establish the vectors.

## Output
Return the four resulting nonnegative integer levels in `[A, B, C, D]` order.
