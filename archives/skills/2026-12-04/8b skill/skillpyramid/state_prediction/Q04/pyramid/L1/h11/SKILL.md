---
name: state-prediction-q04-h11
description: |
  Skill: Color-Based Card Swap with Position-Dependent Rearrangement (SPLIT Case Delegated)
---

### Skill: Color-Based Card Swap with Position-Dependent Rearrangement (SPLIT Case Delegated)

**Rules Supported by Trajectory H11:**
1. **BOTH_LEFT/RIGHT Swap**: When both cards of a color are in the same half (positions 1–3 or 4–6), pressing the corresponding key swaps them **within that half**.  
   - *Example*: Pressing **K1 (Red)** swaps both red cards within the same half (positions 1–3 or 4–6).  
   - *Note*: This rule is **tentative** due to conflicting observations (e.g., card movement to non-half positions), but remains the primary mechanism for non-SPLIT cases.

**Unresolved Cases:**
- **BOTH_LEFT/RIGHT Confusion**: Some steps suggest alternative mechanics (e.g., moving cards to the front), but these are **not universally supported**.  
- **Key Order Dependency**: The trajectory uses K1, K2, K2, K3, K2 to achieve the goal, implying order matters, but the exact relationship remains **unclear**.

**Citations:**
- Trajectory H11: Steps 1–5 demonstrate position-dependent swaps, with K2 (Green) and K3 (Blue) showing split/both-half behavior.  
- The terminal reward (1) confirms the goal was achieved via these rules, but **individual steps may have incorrect assumptions**.  

**Workflow Adjustments:**
- For SPLIT configurations, delegate to `split-case-right-to-left` to ensure consistent behavior.  
- For BOTH_LEFT/RIGHT, retain local logic for position-based swaps.  

**Verification:**
- Confirm BOTH_LEFT/RIGHT swaps occur within the same half.  
- Validate SPLIT cases use `split-case-right-to-left` to move the right card to the left half.  

**Constraints / Guardrails:**
- **BOTH_LEFT/RIGHT**: Only applicable when both cards are in the same half.  
- **SPLIT**: Delegated to `split-case-right-to-left`; does not handle BOTH_LEFT, BOTH_RIGHT, or untested cases.  
- **Key Order**: Assumes trajectory-specific key sequences may influence outcomes but does not enforce strict dependencies.  

[reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: Right-to-left half card movement]
