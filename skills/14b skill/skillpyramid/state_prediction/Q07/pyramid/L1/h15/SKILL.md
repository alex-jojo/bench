---
name: state-prediction-q07-h15
description: |
  Provisional Skill for Instance Q07 using color-positional-rearrangement
---

### Provisional Skill for Instance Q07

**Observed Rules:**
- **K1 (B):**  
  When both **B** cards are in the **left half** (positions 1–3), pressing **K1** triggers a color-based positional rearrangement for blue cards.  
  *Evidence:* Step 3: `["B20", "G17", "B27", "G88", ...]` → `["G88", "B20", "G17", "B27", ...]`.

- **K2 (R):**  
  When both **R** cards are in the **left half** (positions 1–3), pressing **K2** triggers a color-based positional rearrangement for red cards.  
  *Evidence:* Step 1: `["R94", ..., "B20", ...]` → `["B20", ..., "R94", ...]`.

- **K3 (G):**  
  When **G** cards are **split** (one in left, one in right), pressing **K3** triggers a color-based positional rearrangement for green cards.  
  *Evidence:* Step 2: `["G17", ..., "G88", ...]` → `["G17", ..., "R13", ...]` (positions 3 and 6 swapped).

**Unresolved Cases:**
- **K1 (B):** Effects when both B cards are in the **right half** (positions 4–6) are untested.
- **K2 (R):** Effects when both R cards are in the **right half** (positions 4–6) are untested.
- **K3 (G):** Effects when both G cards are in the **left** or **right half** are untested.

**Applicability:**  
The above rules apply to the observed states in trajectory **H15**. Other scenarios require further testing.

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine their spatial distribution:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **BOTH_RIGHT**: Both cards in positions 4–6
   - **SPLIT**: One card in positions 1–3, the other in positions 4–6
3. [reuse skill: color-positional-rearrangement | when: detected spatial distribution | provides: case-specific queue transformation]

## Verification
- Confirm the spatial distribution was correctly identified.
- Validate that the color-positional-rearrangement skill executed the appropriate transformation for the detected case.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- Unresolved cases (e.g., both cards in right half) remain untested and require further validation.
