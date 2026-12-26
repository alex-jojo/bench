<trajectory_skill id="H01">
## Skill: Predict one valve opening

Compare the selected valve’s assigned pair **before** opening: V1 uses A vs. B, V2 uses B vs. C, and V3 uses C vs. D. Choose HIGH if the left level is greater, EQUAL if they match, or LOW if it is smaller. Apply the matching change vector to all four tanks simultaneously in `[A, B, C, D]` order, then clamp each result at zero.

**Supported changes in this instance:**
- **V1 HIGH:** `(+1, 0, +1, 0)`. H01 step 1: `[8,4,2,3] → [9,4,3,3]`; step 4 repeats the change.
- **V2 HIGH:** `(0, +1, 0, +1)`. H01 step 2: `[9,4,3,3] → [9,5,3,4]`; step 5 repeats the change.
- **V3 LOW:** `(-1, 0, -1, +1)`. H01 step 3: `[9,5,3,4] → [8,5,2,5]`; step 6 repeats the change.

No recorded change was masked by clamping, so under the fixed-change premise the observations rule out other vectors for these three cases. V1 LOW/EQUAL, V2 LOW/EQUAL, and V3 HIGH/EQUAL were not tested; their vectors could match the observed vector for that valve or differ. H01’s reward of 1 confirms that step 6 reached the goal, not that any untested case follows the same rule.
</trajectory_skill>

<trajectory_skill id="H02">
## Provisional valve skill (H02)

Compare the specified valve’s assigned tanks **before** opening: V1 uses A vs. B, V2 uses B vs. C, and V3 uses C vs. D. Select HIGH (`>`), EQUAL (`=`), or LOW (`<`). Apply only that valve’s change vector in `[A, B, C, D]` order, simultaneously, then floor each level at zero.

**Established changes from H02** (no clipping in these observations):

- **V1 EQUAL:** `[0,+1,0,0]` — step 1: `[8,8,7,2] → [8,9,7,2]`.
- **V1 HIGH:** `[+1,0,+1,0]` — steps 4 and 6: `[10,9,9,2] → [11,9,10,2]` and `[11,8,11,1] → [12,8,12,1]`.
- **V2 LOW:** `[0,-1,+1,-1]` — step 5: `[11,9,10,2] → [11,8,11,1]`.
- **V3 HIGH:** `[+1,0,+1,0]` — steps 2 and 3: `[8,9,7,2] → [9,9,8,2] → [10,9,9,2]`.

The observations rule out changes being confined to the assigned pair: for example, V1 HIGH raises C. V1 HIGH and V3 HIGH match here, but that does not establish a shared rule for other cases. **Untested:** V1 LOW, V2 HIGH/EQUAL, and V3 EQUAL/LOW; no allowed change vector is ruled out for those cases.

H02’s reward of 1 confirms that step 6 reached the goal within budget. The individual before/after observations establish the changes.
</trajectory_skill>

<trajectory_skill id="H03">
## Provisional valve skill — H03

Compare the assigned tanks **before** opening the specified valve: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH for left > right, EQUAL for left = right, and LOW for left < right. Apply only that valve’s four changes simultaneously in `[A, B, C, D]` order, then floor each level at zero.

**Supported changes** (`before → after`, all from H03):

- **V1 EQUAL:** `[0,+1,0,0]` — step 3: `[6,6,8,3] → [6,7,8,3]`.
- **V1 HIGH:** `[+1,0,+1,0]` — step 6: `[7,6,10,2] → [8,6,11,2]`.
- **V2 EQUAL:** `[0,0,+1,0]` — step 1: `[5,6,6,3] → [5,6,7,3]`.
- **V2 LOW:** `[0,-1,+1,-1]` — step 4: `[6,7,8,3] → [6,6,9,2]`.
- **V3 HIGH:** `[+1,0,+1,0]` — steps 2 and 5: `[5,6,7,3] → [6,6,8,3]` and `[6,6,9,2] → [7,6,10,2]`.

No recorded level was clipped, so each observation fixes the exact vector for that valve and comparison under this instance’s fixed-change rule. The assigned pair selects the comparison; it does not limit which tanks can change. **Untested:** V1 LOW, V2 HIGH, and V3 EQUAL or LOW. Those cases could match known vectors or differ; do not assume symmetry or no change.

H03 earned **0** because it exhausted six openings at `[8,6,11,2]` without reaching `[10,5,12,2]`. That outcome does not invalidate any recorded transition.
</trajectory_skill>

<trajectory_skill id="H04">
### Provisional valve skill — H04

Compare the assigned tanks **before** opening the specified valve: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH for left > right, EQUAL for left = right, and LOW for left < right. Apply the matching change once, simultaneously in `[A, B, C, D]` order, then floor each result at zero.

- **V1 HIGH → `[+1, 0, +1, 0]`** (H04 steps 1 and 5): A and C rose; B and D stayed unchanged.
- **V2 LOW → `[0, −1, +1, −1]`** (H04 step 4): A stayed unchanged, B and D fell, and C rose.
- **V3 EQUAL → `[0, 0, 0, +1]`** (H04 steps 2 and 6): only D rose.
- **V3 LOW → `[−1, 0, −1, +1]`** (H04 step 3): A and C fell, B stayed unchanged, and D rose.

No observed change was masked by flooring. Under the fixed-per-case model, these observations determine the listed vectors and rule out a general restriction to the assigned pair. **Untested:** V1 EQUAL/LOW, V2 HIGH/EQUAL, and V3 HIGH. Their vectors might match observed ones or differ; do not assume symmetry or no change.

H04 earned 0 because it exhausted six moves at `[9, 4, 11, 12]` rather than reaching `[10, 4, 12, 11]`. That does not invalidate any recorded transition or show that the goal was unreachable.
</trajectory_skill>

<trajectory_skill id="H05">
## Provisional skill: Predict one valve opening

Compare the **before** levels of the specified valve’s pair: V1 = A:B, V2 = B:C, V3 = C:D. Use **HIGH** if left > right, **EQUAL** if they match, and **LOW** if left < right. Add the matching change vector to `[A, B, C, D]` simultaneously, then floor each result at zero. Do not apply changes from the other valves.

**Supported changes from H05:**
- **V1 EQUAL:** `(0, +1, 0, 0)` — step 3, `[6,6,9,4] → [6,7,9,4]`.
- **V2 EQUAL:** `(0, 0, +1, 0)` — step 1, `[6,7,7,5] → [6,7,8,5]`.
- **V2 LOW:** `(0, −1, +1, −1)` — steps 2 and 4 both show B and D falling by one and C rising by one.
- **V3 HIGH:** `(+1, 0, +1, 0)` — steps 5 and 6 both show A and C rising by one.

All recorded starting levels were positive, so zero-flooring did not hide any changes. These observations rule out other vectors for the listed cases under this instance’s fixed-change model, including pair-only changes for V2 LOW and V3 HIGH. **Untested:** V1 HIGH/LOW, V2 HIGH, and V3 EQUAL/LOW. For those cases, zero and nonzero changes remain possible; do not borrow a vector from another case. H05’s reward of 1 confirms that step 6 reached the goal, not that any untested case behaves a particular way.
</trajectory_skill>

<trajectory_skill id="H06">
## Skill: Predict a single valve opening

Compare the assigned tanks **before** opening the valve: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use **HIGH** if the left level is greater, **EQUAL** if they match, and **LOW** otherwise. Apply only the selected valve’s change vector in `[A, B, C, D]` order, simultaneously, then clamp negative levels to zero.

**Established changes for this instance** (trajectory `H06`, steps numbered from 1):

- **V1 EQUAL:** `[0,+1,0,0]` — step 3, `[3,3,4,5] → [3,4,4,5]`.
- **V1 LOW:** `[-1,+1,-1,0]` — step 5, `[3,4,5,5] → [2,5,4,5]`.
- **V2 EQUAL:** `[0,0,+1,0]` — steps 1 and 4, `[3,3,3,4] → [3,3,4,4]` and `[3,4,4,5] → [3,4,5,5]`.
- **V3 EQUAL:** `[0,0,0,+1]` — step 2, `[3,3,4,4] → [3,3,4,5]`.
- **V3 LOW:** `[-1,0,-1,+1]` — step 6, `[2,5,4,5] → [1,5,3,6]`.

All recorded starting levels were positive, so clamping hid no changes. Under the fixed-vector model, these observations rule out other vectors for the recorded cases, including pair-only changes for V1 LOW and V3 LOW. **V1 HIGH, V2 HIGH, V2 LOW, and V3 HIGH are untested**: their vectors could match a recorded vector or differ. `H06` earned reward 1 by reaching its goal; the individual transitions, not the reward, establish the vectors.
</trajectory_skill>

<trajectory_skill id="H07">
## Skill: Predict one valve opening

Compare the specified valve’s pair **before** opening: V1 uses A/B, V2 uses B/C, and V3 uses C/D. The case is HIGH if the left level is greater, EQUAL if they match, and LOW if the left level is smaller. Apply the matching change vector once, simultaneously in `[A, B, C, D]` order, then clamp each level to zero if needed.

**Supported changes in trajectory H07** (step numbers are 1-based; no clipping obscured these observations):

- **V1 EQUAL → `(0, +1, 0, 0)`**: step 2, `[4,4,5,4] → [4,5,5,4]`.
- **V1 LOW → `(-1, +1, -1, 0)`**: steps 4 and 6, `[4,5,6,4] → [3,6,5,4]` and `[4,6,6,4] → [3,7,5,4]`.
- **V2 EQUAL → `(0, 0, +1, 0)`**: steps 1 and 3, `[4,4,4,4] → [4,4,5,4]` and `[4,5,5,4] → [4,5,6,4]`.
- **V3 HIGH → `(+1, 0, +1, 0)`**: step 5, `[3,6,5,4] → [4,6,6,4]`.

Use these vectors for the same valve and comparison in this instance, under the fixed-change rule. V1 HIGH, V2 HIGH/LOW, and V3 EQUAL/LOW are untested: neither a no-op nor a nonzero change is ruled out for those cases. The recorded EQUAL cases do rule out a no-op for V1 and V2 in that case, and V1 LOW and V3 HIGH show that changes need not stay within the compared pair.

H07’s reward of 0 means the six-step budget expired without reaching the goal; it does not invalidate the recorded transitions.
</trajectory_skill>

<trajectory_skill id="H08">
## Predict one valve opening

Compare the assigned tanks **before** opening the specified valve: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH if the left level is greater, EQUAL if they match, and LOW if it is smaller. Apply the matching change vector once, simultaneously in `[A, B, C, D]` order, then clamp each level at zero.

**Supported changes from trajectory H08** (steps numbered from 1):

- **V3 LOW:** `[-1, 0, -1, +1]` — step 1: `[3,2,3,6] → [2,2,2,7]`.
- **V2 EQUAL:** `[0, 0, +1, 0]` — step 2: `[2,2,2,7] → [2,2,3,7]`.
- **V2 LOW:** `[0, -1, +1, -1]` — steps 3–4: `[2,2,3,7] → [2,1,4,6] → [2,0,5,5]`.
- **V1 HIGH:** `[+1, ?, +1, 0]` — step 5: `[2,0,5,5] → [3,0,6,5]`.
- **V3 HIGH:** `[+1, ?, +1, 0]` — step 6: `[3,0,6,5] → [4,0,7,5]`.

For each HIGH case above, B stayed at zero, so its raw change could independently be `-1` or `0`; `+1` is ruled out. If B starts positive, keep both possibilities. V1 LOW, V1 EQUAL, V2 HIGH, and V3 EQUAL were untested; do not assume they have no effect or borrow another case’s vector.

H08 earned `0` because it exhausted six openings without reaching `[6,0,9,3]`. That outcome does not invalidate the recorded transitions or show that the goal was unreachable.
</trajectory_skill>

<trajectory_skill id="H09">
## Provisional skill: Predict one valve opening

Compare the assigned tanks **before** opening the valve: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH for left > right, EQUAL for left = right, and LOW for left < right. Apply only the selected valve’s four changes simultaneously in `[A, B, C, D]` order, then floor each result at zero.

**Supported changes from H09** (steps numbered from 1):

- **V1 EQUAL:** `[0, +1, 0, 0]` (step 2, A = B = 7).
- **V1 LOW:** `[-1, +1, -1, 0]` (step 3, A = 7 < B = 8).
- **V2 HIGH:** `[0, +1, 0, +1]` (steps 4 and 6, B > C in both).
- **V3 EQUAL:** `[0, 0, 0, +1]` (step 1, C = D = 5).
- **V3 LOW:** `[-1, 0, -1, +1]` (step 5, C = 4 < D = 7).

No recorded change was masked by flooring, so these vectors are determined for their cases under this instance’s fixed-change rule. The LOW examples rule out restricting changes to the compared tanks, and the recorded EQUAL cases rule out a no-op for V1 and V3. **V1 HIGH, V2 EQUAL, V2 LOW, and V3 HIGH are untested**; a no-op or a nonzero change remains possible in each.

H09 earned 0 because it exhausted its six-step budget at `[5, 11, 3, 9]`, short of `[6, 12, 4, 9]`. All six observed transitions still count as evidence.
</trajectory_skill>

<trajectory_skill id="H10">
## Provisional valve skill — H10

Compare the assigned tanks **before** opening the valve: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH for left > right, EQUAL for a tie, and LOW for left < right. Apply only the selected valve’s change vector, simultaneously in `[A, B, C, D]` order, then clamp each level to zero if it would go negative.

**Changes supported by H10:**
- **V3 EQUAL:** `[0, 0, 0, +1]` — step 1: `[10,10,2,2] → [10,10,2,3]`.
- **V1 EQUAL:** `[0, +1, 0, 0]` — step 2: `[10,10,2,3] → [10,11,2,3]`.
- **V1 LOW:** `[-1, +1, -1, 0]` — step 3: `[10,11,2,3] → [9,12,1,3]`.
- **V3 LOW:** `[-1, 0, -1, +1]` — step 4: `[9,12,1,3] → [8,12,0,4]`.
- **V2 HIGH:** `[0, +1, ?, +1]` — steps 5–6: `[8,12,0,4] → [8,13,0,5] → [8,14,0,6]`. C starts at zero both times, so its change could be `0` or `−1`; `+1` is ruled out. A V2 HIGH observation with C positive would distinguish the two.

**Untested:** V1 HIGH, V2 EQUAL, V2 LOW, and V3 HIGH. Use the identified vectors for the same valve and comparison in this instance, per the fixed-vector premise; don’t extrapolate across cases or assume only the assigned tanks can change. H10’s reward of `1` confirms the goal was reached, not that untested cases or the hidden V2 change were resolved.
</trajectory_skill>

<trajectory_skill id="H11">
## Provisional skill: Predict one valve opening

Compare the assigned tanks in the **before** state: V1 uses A vs. B, V2 uses B vs. C, and V3 uses C vs. D. Use **HIGH** if the left level is greater, **EQUAL** if they match, and **LOW** otherwise. Apply only the selected valve’s change vector, in `[A, B, C, D]` order, simultaneously; then clamp each level at zero.

**Supported changes from H11** (step numbers are chronological):

- **V3 EQUAL:** `[0, 0, 0, +1]` — step 1: `[3,3,2,2] → [3,3,2,3]`.
- **V1 EQUAL:** `[0, +1, 0, 0]` — step 2: `[3,3,2,3] → [3,4,2,3]`.
- **V1 LOW:** `[-1, +1, -1, 0]` — step 3: `[3,4,2,3] → [2,5,1,3]`.
- **V2 HIGH:** `[0, +1, 0, +1]` — steps 4–5: `[2,5,1,3] → [2,6,1,4] → [2,7,1,5]`.
- **V3 LOW:** `[-1, 0, -1, +1]` — step 6: `[2,7,1,5] → [1,7,0,6]`.

All recorded starting levels were positive, so no change was hidden by clamping. The observed vectors rule out alternatives for those same valve/case pairs **under the instance’s fixed-change rule**. In particular, equality was not a no-op in the two recorded EQUAL openings; **V2 EQUAL** was untested and could still be a no-op. **V1 HIGH, V2 LOW, and V3 HIGH** were also untested. Do not infer those vectors from another valve or comparison case.

H11 earned **0** because it exhausted its six-step budget at `[1,7,0,6]` instead of reaching `[1,6,0,7]`. All six transitions still count as evidence.
</trajectory_skill>

<trajectory_skill id="H12">
## Provisional skill: predict one valve opening

Compare the selected valve’s pair **before** opening it: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH if the left level is greater, EQUAL if they match, and LOW if it is smaller. Apply only that valve’s four changes simultaneously in `[A, B, C, D]` order, then clamp each level at zero.

**Supported changes in this instance (trajectory H12):**
- **V1 LOW:** `[-1, +1, -1, 0]` (steps 3–4). Step 4 shows A dropping from 1 to 0, so its decrement is observable.
- **V2 LOW:** `[0, -1, +1, -1]` (step 2: `[2,6,8,9] → [2,5,9,8]`).
- **V2 EQUAL:** `[0 or -1, 0, +1, 0]` (step 5: `[0,7,7,8] → [0,7,8,8]`). A’s unchanged zero rules out `+1` but cannot distinguish no change from a clamped decrement. An EQUAL observation with A above zero would resolve this.
- **V3 EQUAL:** `[0, 0, 0, +1]` (steps 1 and 6). Step 1 establishes no change to A while it is positive; step 6 alone would leave A’s change ambiguous.

**Untested:** V1 HIGH and EQUAL, V2 HIGH, and V3 HIGH and LOW. Do not borrow changes from a different case. H12’s reward of 1 confirms it reached the goal on step 6; the individual transitions, not the reward, establish the changes above.
</trajectory_skill>

<trajectory_skill id="H13">
## Skill: Predict one valve opening

Compare the active valve’s assigned tanks **before** opening: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use **HIGH** if the left level is greater, **EQUAL** if they match, and **LOW** otherwise. Add the matching change vector once, simultaneously in `[A, B, C, D]` order, then clamp each result to zero if it would be negative.

**Supported changes from trajectory H13:**
- **V1 HIGH → `[+1, 0, +1, 0]`** (steps 3 and 6).
- **V2 HIGH → `[0, +1, 0, +1]`** (steps 2 and 5).
- **V3 LOW → `[-1, 0, -1, +1]`** (steps 1 and 4).

Each vector was observed twice without clamping, so the recorded transitions uniquely determine these three cases under the fixed-change model. They also rule out changes being confined to the assigned pair in those cases; the pair selects the comparison, not which tanks can change.

**Untested:** V1 LOW/EQUAL, V2 LOW/EQUAL, and V3 HIGH/EQUAL. For each, zero and nonzero vectors remain possible; do not borrow a vector from another case. H13’s reward of 1 confirms that step 6 reached the goal `[9, 6, 4, 9]`; it does not establish any untested rule.
</trajectory_skill>

<trajectory_skill id="H14">
## Provisional valve skill — H14

Compare the specified valve’s pair **before** opening: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH if the left level is greater, EQUAL if they match, and LOW otherwise. Apply only that valve’s four changes simultaneously in `[A, B, C, D]` order, then clamp each level at zero.

- **V3 LOW → `[-1, 0, -1, +1]`.** H14 step 1 had `C=7 < D=10`: `[9,10,7,10] → [8,10,6,11]`. This rules out a change confined to C and D for this case, since A also fell.
- **V2 HIGH → `[0, +1, 0, +1]`.** H14 steps 2–7 all had `B > C`. Each raised B and D by one, taking `[8,10,6,11]` to `[8,16,6,17]` over six openings.

No recorded change was masked by clamping, so the observations uniquely identify these two vectors under the fixed-case model. H14’s reward of 1 confirms the goal was reached on step 7; it does not resolve the untested cases: **V1 (all), V2 (LOW/EQUAL), and V3 (HIGH/EQUAL)**. Those cases may share a recorded vector or use a different one.
</trajectory_skill>

<trajectory_skill id="H15">
## Provisional skill: Predict a single valve opening

Compare the assigned pair **before** opening the named valve: V1 uses A vs. B, V2 uses B vs. C, and V3 uses C vs. D. Select HIGH (`>`), EQUAL (`=`), or LOW (`<`). Apply the matching change vector simultaneously in `[A, B, C, D]` order, then floor each result at zero. Do not apply either other valve.

**Changes supported by H15** (steps numbered from 1):

- **V1 HIGH:** `[+1, 0, +1, 0]`. Step 3: `[8,3,9,8] → [9,3,10,8]`. Step 8 agrees; its unchanged B at zero alone would allow either `0` or `−1`, but step 3 fixes B’s change at `0`.
- **V2 LOW:** `[0, −1, +1, −1]`. Step 2: `[8,4,8,9] → [8,3,9,8]`; steps 4, 5, and 7 repeat the pattern.
- **V3 EQUAL:** `[0, 0, 0, +1]`. Step 1: `[8,4,8,8] → [8,4,8,9]`, ruling out a no-op for this case.
- **V3 HIGH:** `[+1, 0, +1, 0]`. Step 6: `[9,1,12,6] → [10,1,13,6]`.

Use these vectors for the same cases in this instance because the task stipulates fixed changes. **Untested:** V1 EQUAL/LOW, V2 HIGH/EQUAL, and V3 LOW. Their vectors could be zero or nonzero; do not infer them by symmetry or assume changes stay within the compared pair (V1 HIGH also changes C).

H15 earned reward `1` by reaching `[11,0,15,5]` on step 8. The reward reports goal attainment; the individual transitions establish the changes. Budget exhaustion would not invalidate recorded transitions.
</trajectory_skill>

<trajectory_skill id="H16">
## Provisional valve skill — H16

Compare the opened valve’s assigned tanks **before** the action: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH for `left > right`, EQUAL for `left = right`, and LOW for `left < right`. Apply the matching change once, simultaneously in `[A, B, C, D]` order, then clamp each level at zero.

- **V1 HIGH:** `(+1, 0, +1, 0)`. H16 steps 1 and 3: `[8,5,10,9] → [9,5,11,9]` and `[9,4,12,8] → [10,4,13,8]`.
- **V2 LOW:** `(0, −1, +1, −1)`. H16 steps 2 and 4: `[9,5,11,9] → [9,4,12,8]` and `[10,4,13,8] → [10,3,14,7]`.

No clipping masked these changes. Both rules rule out effects confined to the assigned tanks **for those cases**. V1 LOW/EQUAL, V2 HIGH/EQUAL, and all V3 cases are untested; their changes could match a known rule, differ from it, or be zero. H16’s reward of 1 confirms the goal was reached on step 4; the individual transitions establish the rules above.
</trajectory_skill>

<trajectory_skill id="H17">
## Provisional skill: Predict one valve opening

Compare the assigned tanks **before** opening the specified valve: V1 compares A with B, V2 compares B with C, and V3 compares C with D. Use HIGH if the left level is greater, EQUAL if they match, and LOW if it is smaller. Apply the matching change vector simultaneously in `[A, B, C, D]` order, then clamp each result at zero.

**Supported rules from H17**
- **V1 HIGH → `[+1, 0, +1, 0]`.** Steps 2–4 show `[6,2,7,3] → [7,2,8,3] → [8,2,9,3] → [9,2,10,3]`. C rises even though it is outside V1’s assigned pair.
- **V2 LOW → `[0, −1, +1, −1]`.** Steps 1 and 5 show `[6,3,6,4] → [6,2,7,3]` and `[9,2,10,3] → [9,1,11,2]`. Both B and D fall; neither decrease is hidden by clamping.

These vectors are fixed for the observed cases under the instance rules. V1 LOW/EQUAL, V2 HIGH/EQUAL, and all V3 cases are untested: no change and nonzero changes remain possible. The evidence rules out changes confined to the assigned pair for the two observed cases, not for every case.

H17’s reward of 0 means the five-step attempt ended at `[9,1,11,2]` without reaching `[10,2,11,3]`. It does not invalidate any recorded transition or show that the goal was unreachable.
</trajectory_skill>

<trajectory_skill id="H18">
## Provisional valve skill — H18

Compare the selected valve’s pair **before** opening it: V1 uses A vs. B, V2 uses B vs. C, and V3 uses C vs. D. Use HIGH for left > right, EQUAL for a tie, and LOW for left < right. Apply only the selected valve’s change, simultaneously in `[A,B,C,D]` order, then floor each level at zero.

- **V1 HIGH:** `(+1,0,+1,−1 or 0)`. H18 steps 5–6 show `[6,4,10,0] → [7,4,11,0] → [8,4,12,0]`. D started at zero both times, so a decrement and no change are indistinguishable; `+1` is ruled out. A V1 HIGH observation with D above zero would distinguish the two possibilities.
- **V2 EQUAL:** `(0,0,+1,0)`. H18 step 1: `[5,6,6,2] → [5,6,7,2]`.
- **V2 LOW:** `(0,−1,+1,−1)`. H18 steps 3–4: `[6,6,8,2] → [6,5,9,1] → [6,4,10,0]`.
- **V3 HIGH:** `(+1,0,+1,0)`. H18 step 2: `[5,6,7,2] → [6,6,8,2]`.

**Untested:** V1 EQUAL/LOW, V2 HIGH, and V3 EQUAL/LOW. Do not assume these cases are no-ops or copy another case’s change. The assigned pair selects the comparison; it does not limit which tanks can change.

H18 earned `0` because its six openings ended at `[8,4,12,0]` rather than the goal `[7,3,12,0]`. That does not invalidate the recorded transitions or show that the goal is unreachable.
</trajectory_skill>

<trajectory_skill id="H19">
## Skill: Predict one valve opening

Compare the specified valve’s pair **before** opening: V1 uses A vs. B, V2 uses B vs. C, and V3 uses C vs. D. Choose HIGH if the left level is greater, EQUAL if it matches, or LOW if it is smaller. Apply the matching change vector simultaneously in `[A, B, C, D]` order, flooring each result at zero. Do not apply either inactive valve’s rule.

**Supported changes in this instance** (steps are numbered from 1):

- **V1 HIGH:** `[+1, 0, +1, 0]` — H19 steps 5 and 7.
- **V2 EQUAL:** `[0, 0, +1, 0]` — H19 step 1, `[8,7,7,7] → [8,7,8,7]`.
- **V2 LOW:** `[0, -1, +1, -1]` — H19 steps 2 and 4.
- **V3 HIGH:** `[+1, 0, +1, 0]` — H19 steps 3 and 6.

All recorded starting levels were positive, so clipping did not hide any changes. H19 step 1 rules out a no-op for **V2 EQUAL** under this instance’s fixed-rule model, but says nothing about **V2 HIGH**. V1 EQUAL/LOW and V3 EQUAL/LOW are also untested: their vectors could match a known case or differ. Don’t assume symmetry or generalize beyond this instance.

H19 earned 0 because it exhausted its seven openings at `[12,5,14,5]`, short of the goal `[13,6,14,6]`. That outcome does not invalidate the observed transitions or rule out a different sequence reaching the goal.
</trajectory_skill>

<trajectory_skill id="H20">
## Provisional skill: predict one valve opening

Compare the assigned tanks in the **before** state: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use HIGH if the left level is greater, EQUAL if they match, and LOW otherwise. Apply only the opened valve’s four changes simultaneously in `[A, B, C, D]` order, then clamp each result at zero.

**Supported changes from H20** (steps numbered from 1):

- **V1 HIGH → `(+1, 0, +1, 0)`**. Step 3: `[8,6,11,9] → [9,6,12,9]`.
- **V2 LOW → `(0, -1, +1, -1)`**. Steps 1 and 6: `[7,7,9,10] → [7,6,10,9]` and `[11,6,14,9] → [11,5,15,8]`.
- **V3 HIGH → `(+1, 0, +1, 0)`**. Steps 2, 4, 5, 7, and 8 agree; for example, step 2: `[7,6,10,9] → [8,6,11,9]`.

No observed change was masked by clamping. Under the instance’s fixed-change rule, these observations identify the vectors for the listed cases and rule out changes confined to the assigned pair in those cases. The matching V1 and V3 vectors do not imply that their other cases match.

**Untested:** V1 LOW/EQUAL, V2 HIGH/EQUAL, and V3 LOW/EQUAL. H20 starts with A = B, but opens V2, so it provides no evidence for V1 EQUAL. For each untested case, no change and nonzero changes both remain possible. H20’s reward of 0 means it exhausted its eight-opening budget without reaching the goal; all eight transitions still count as evidence.
</trajectory_skill>