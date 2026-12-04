---
name: state-prediction-r08-h14
description: |
  Provisional Skill for Instance with Reused Toggle Logic
---

### Provisional Skill for Instance

**Observed Effects:**
- **K2 (CD)** toggles tracks involving **C** or **D**. In state H14-step1, pressing K2 removes **BC**. In H14-step4, pressing K2 adds **AC**.
- **K3 (BE)** toggles tracks involving **B** or **E**. In H14-step2, pressing K3 removes **BE**. In H14-step3, pressing K3 adds **CD**.

**Supported Rules:**
- **K2 (CD)**: When pressed, it toggles a track involving **C** or **D**, but the specific track depends on the current map state (e.g., removes **BC** in H14-step1, adds **AC** in H14-step4).
- **K3 (BE)**: When pressed, it toggles a track involving **B** or **E** (e.g., removes **BE** in H14-step2, adds **CD** in H14-step3).

**Unresolved Cases:**
- The relationship between the inspection pair (e.g., **CD** for K2) and the actual track toggled is inconsistent. For example, pressing K2 (CD) removes **BC** (not CD) in H14-step1, and adds **AC** (not CD) in H14-step4. This suggests the button's effect may not strictly align with its inspection pair.
- The rule for K3 (BE) also shows inconsistency, as pressing it adds **CD** (not BE) in H14-step3.

**Evidence Summary:**
- **K2** toggles tracks involving **C** or **D** (e.g., H14-step1: removes BC; H14-step4: adds AC).
- **K3** toggles tracks involving **B** or **E** (e.g., H14-step2: removes BE; H14-step3: adds CD).

**Note:** The inspection pairs (e.g., K2: CD) do not directly map to the observed track changes (e.g., BC, AC), indicating that the button's effect may depend on the current map state rather than the fixed inspection pair. Further data is needed to confirm this pattern.

# Provisional Skill for Instance

## Purpose
Provisional analysis of button press effects on track toggles, with delegated core toggle logic

## When to Use
When analyzing button press outcomes in state H14, particularly when tracking anomalies in inspection pair alignment

## Inputs / Expected Context
- The current track map state
- The inspection pair assigned to the pressed button (AB, CD, or BE)
- The connectivity status of the inspection pair (direct, indirect, or disconnected)

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press occurs | provides: toggle inspection pair track based on connectivity]
2. Verify the toggle outcome against expected inspection pair (AB/CD/BE) vs actual track modification
3. Document discrepancies where the modified track does not match the inspection pair (e.g., K2 modifying AC instead of CD)

## Verification
- Confirm the track between the inspection pair is toggled as per [button-toggle-inspection-pair-track]
- Cross-check with observed effects to identify anomalies where the modified track differs from the inspection pair

## Constraints / Guardrails
- Only the inspection pair's track is affected by the toggle operation
- Anomalies (e.g., K2 adding AC instead of CD) are noted as unresolved but do not invalidate the core toggle rule
- This skill preserves original observations while delegating the core toggle mechanism

## Output
- Documented toggle outcomes with explicit reference to inspection pair vs actual track modification
- Flagged anomalies for further investigation
