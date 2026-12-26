---
name: state-prediction-q08-h18
description: |
  Apply color-based card rearrangement using shared position-case detection
---

### Provisional Skill: Color-Based Rearrangement Rules

**Supported Rules:**  
1. **For K3 (Blue):**  
   - **SPLIT Case:** When both blue cards are in different halves, pressing K3 moves both to the left half.  
   - **BOTH_LEFT Case:** When both blue cards are in the left half, pressing K3 swaps their positions.  

2. **For K1 (Green):**  
   - **BOTH_RIGHT Case:** When both green cards are in the right half, pressing K1 moves the leftmost green card to the front.  

3. **For K2 (Red):**  
   - **BOTH_RIGHT Case:** When both red cards are in the right half, pressing K2 swaps their positions.  

**Applicability:**  
- These rules apply to the specific instance where the same key-color pair and case (SPLIT, BOTH_LEFT, BOTH_RIGHT) consistently use the same rearrangement rule.  
- The rules are derived from the trajectory's observed transitions.  

**Unresolved Cases:**  
- **BOTH_LEFT for K1 (Green):** Untested in this trajectory.  
- **BOTH_LEFT for K2 (Red):** Similarly untested.  

**Evidence:**  
- **K3 (Blue):** Step 1: split → both left; Step 2: both left → swapped.  
- **K1 (Green):** Step 3: both right → leftmost moved to front.  
- **K2 (Red):** Step 4: both right → swapped.  

**Terminal Outcome:**  
Goal achieved within budget.  

**Caveat:**  
Rules are provisional and task-specific.  

## Purpose
Apply color-based card rearrangement using shared position-case detection logic.

## When to Use
- When initiating a key press for a color (G, R, B) to rearrange cards based on their positions.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target color (G, R, or B) associated with a key (K1, K2, or K3).

## Workflow
1. **Determine Key-Color Mapping:**  
   - K1 → Green (G)  
   - K2 → Red (R)  
   - K3 → Blue (B)  

2. **Detect Position Case:**  
   ```text
   [reuse skill: detect-position-case-and-move | when: color detected | provides: position-case analysis]
   ```  
   Pass the queue and target color to detect position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

3. **Apply Movement:**  
   - **BOTH_LEFT:** Swap positions (specific to K3/Blue).  
   - **BOTH_RIGHT:** Move leftmost card to left half (specific to K1/Green or K2/Red).  
   - **SPLIT:** Move rightmost card to left half (specific to K3/Blue).  

## Verification
- Confirm movement aligns with detected position case.  
- Ensure queue state reflects applied rearrangement.  

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist.  
- Movement rules are task-specific and must be customized for each color/key pair.  

## Output
- Updated queue state after applying position-case-specific movement.
