---
name: state-prediction-r03-h03
description: |
  Skill: Button Press Effects Based on Station Relationships
---

### Skill: Button Press Effects Based on Station Relationships

**Observed Patterns from Trajectory H03:**

1. **K1 (AB):**
   - **Indirect Relationship (A-B connected via E):** Pressing K1 removes **BE**, breaking the indirect path between A and B, making them **disconnected**.
   - **Disconnected Relationship (A-B no path):** Pressing K1 adds **AC**, creating a new connection but unrelated to the AB pair.

2. **K2 (CD):**
   - **Disconnected Relationship (C-D no path):** Pressing K2 removes **BD**, which might disrupt an indirect path (D-B-E-C), but this is unclear due to incomplete context.
   - **Disconnected Relationship (C-D no path):** Pressing K2 later adds **CD**, directly connecting the pair.

3. **K3 (BE):**
   - **Direct Relationship (B-E connected):** Pressing K3 adds **DE**, extending the network but not directly tied to the BE pair.

**Supported Rules:**
- Pressing a button **can** remove a track in an **indirect** path (e.g., K1 removing BE when A-B are indirect).
- Pressing a button **can** add a **direct** track between its assigned pair (e.g., K2 adding CD when C-D are disconnected).

**Applicability:**
- These effects depend on the **pre-press relationship** (direct/indirect/disconnected) between the inspection pair.
- **K1 and K2** show varying effects (removal vs. addition) based on the initial state, suggesting context-dependent behavior.

**Unresolved Cases:**
- **K1** adds **AC** (unrelated to AB) when A-B are disconnected, which is **untested** and **not ruled out** by current evidence.
- **K2** removes **BD** in one step but adds **CD** in another, indicating inconsistent behavior unless additional context is available.

**Evidence:**
- Trajectory H03 (steps 1–5) confirms the above, but **does not establish always/never rules** due to variable outcomes.

## Purpose
Analyze button press effects on track connectivity based on pre-press station relationships (direct/indirect/disconnected).

## When to Use
When evaluating how a button press (K1, K2, K3) affects the track map, specifically for the inspection pair assigned to that button (AB, CD, BE).

## Inputs / Expected Context
- Current track map state.
- Pre-press relationship classification (direct/indirect/disconnected) for the inspection pair.

## Workflow
1. Identify the inspection pair assigned to the pressed button (e.g., K1 → AB, K2 → CD, K3 → BE).
2. Determine the pre-press relationship between the pair's stations.
3. [reuse skill: button-toggle-state-dependent-track | when: button press | provides: track toggle based on pre-press relationship]
4. Document the resulting track modification and its impact on station connectivity.

## Verification
- Confirm the toggle aligns with the pre-press relationship classification.
- Validate that the modified track adheres to the problem's rule: "the same button and relationship always select the same edit."

## Constraints / Guardrails
- The toggle action is state-dependent and cannot be predicted without knowing the pre-press relationship.
- This skill does not resolve edge cases where multiple tracks could be toggled (e.g., K3 toggling BC or DE when BE is disconnected).

## Output
A documented analysis of how the button press modified the track map, including the specific track changed and its effect on station connectivity.
