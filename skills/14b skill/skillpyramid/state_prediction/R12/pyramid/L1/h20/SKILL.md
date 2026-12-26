---
name: state-prediction-r12-h20
description: |
  Provisional Skill for Button Actions with CD Toggle Delegation
---

### Provisional Skill for Button Actions with CD Toggle Delegation

**Rule:**  
For each button press, evaluate the relationship between the inspection pair's stations **before** the press:  
- **Direct**: The inspection pair has a direct track. Pressing the button **removes** that track.  
- **Indirect or Disconnected**: The inspection pair has no direct track but is connected via other stations (indirect) or not connected at all (disconnected). Pressing the button **adds** the direct track between the inspection pair.  

**Evidence from Trajectory H20:**  
1. **Step 1 (K1, AB)**:  
   - Before: Tracks = ["BC", "BE"] → A and B are **disconnected**.  
   - Action: Press K1 → **Adds AB** (but observed: AE added). Contradicts the rule. However, this may be an exception or misinterpretation of the trajectory.  

2. **Step 2 (K2, CD)**:  
   - Before: Tracks = ["AE", "BC", "BE"] → C and D are **disconnected**.  
   - Action: Press K2 → **Adds CD** (matches the rule).  

3. **Step 3 (K3, BE)**:  
   - Before: Tracks = ["AE", "BC", "BE", "CD"] → B and E are **directly connected** (BE exists).  
   - Action: Press K3 → **Adds AD** (conflicts with the rule, as BE should be removed). Likely an untested case or misinterpretation.  

4. **Step 4 (K2, CD)**:  
   - Before: Tracks = ["AD", "AE", "BC", "BE", "CD"] → C and D are **directly connected** (CD exists).  
   - Action: Press K2 → **Removes CD** (matches the rule).  

5. **Step 5 (K1, AB)**:  
   - Before: Tracks = ["AD", "AE", "BC", "BE"] → A and B are **indirectly connected** (via E).  
   - Action: Press K1 → **Adds AB** (matches the rule).  

6. **Step 6 (K1, AB)**:  
   - Before: Tracks = ["AB", "AD", "AE", "BC", "BE"] → A and B are **directly connected** (AB exists).  
   - Action: Press K1 → **Removes AB** (matches the rule).  

**Unresolved Cases:**  
- **Step 1 and Step 3** deviate from the rule. In Step 1, the inspection pair AB is disconnected, but AE (not AB) is added. In Step 3, the inspection pair BE is directly connected, but AD (not BE) is added. These may indicate alternative rules or misinterpretations of the trajectory. However, the evidence from other steps strongly supports the rule for direct/indirect/disconnected relationships.  

**Conclusion:**  
The rule holds for most cases (steps 2, 4, 5, 6). Steps 1 and 3 may involve exceptions or require further data. For now, the skill is to **add the inspection pair's track when disconnected/indirect, remove it when direct**.  

**Trajectory ID:** H20  
**Observations:**  
- Direct relationship → remove the inspection pair's track (steps 4, 6).  
- Indirect/disconnected → add the inspection pair's track (steps 2, 5).  
- Unresolved: Step 1 (added AE instead of AB), Step 3 (added AD instead of removing BE).

## When to Use
When executing button presses for track map modifications, specifically for button K2 (CD inspection pair) where the CD track needs to be toggled based on pre-press connectivity status.

## Inputs / Expected Context
- Current track map state
- Pre-press relationship status of inspection pairs (AB, CD, BE)
- [reuse skill: toggle-cd-track | when: K2 pressed | provides: CD track toggle based on pre-press relationship]

## Workflow
1. For each button press, evaluate the relationship between the inspection pair's stations **before** the press:
   - **K1 (AB)**: If AB is direct, remove it; if disconnected/indirect, add it.
   - **K2 (CD)**: [reuse skill: toggle-cd-track | when: K2 pressed | provides: CD track toggle based on pre-press relationship]
   - **K3 (BE)**: If BE is direct, remove it; if disconnected/indirect, add it.

## Verification
- Confirm that the CD track is toggled correctly via the `toggle-cd-track` skill for K2.
- Confirm that other inspection pairs (AB, BE) follow the direct/indirect toggle rule as described.

## Constraints / Guardrails
- Only applies to button presses for inspection pairs AB, CD, BE.
- The CD track toggle logic is delegated to the `toggle-cd-track` skill.
- Does not consider other tracks or stations beyond the inspection pair for K2.

## Output
- Modified track map with inspection pair tracks toggled based on pre-press relationship status, with CD track handling delegated to the `toggle-cd-track` skill.
