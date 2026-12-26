---
name: state-prediction-q04-h15
description: |
  Skill that applies SPLIT case rearrangement with known exceptions for K3 (B)
---

### Skill:  
**Rule:** When pressing a key for a color in a SPLIT configuration, move the right card to the left half using the shared operation. **Exception:** For K3 (B), observed behavior may differ (right card moved to right half in step 2).  
**Applicability:** Applies to K1 (R), K2 (G), and K3 (B) in SPLIT configurations, with noted inconsistency for K3 (B).  

### Purpose
Applies the SPLIT case rearrangement rule with known exceptions for K3 (B).

### When to Use
- When a key (K1, K2, or K3) is pressed for a color (R, G, or B) in a SPLIT configuration (one card in left half, one in right half).

### Inputs / Expected Context
- A queue of six distinct cards with two cards of the inspected color in positions 1–3 (left half) and 4–6 (right half).

### Workflow
1. Identify the inspected color based on the pressed key (K1=R, K2=G, K3=B).  
2. Confirm the color is in a SPLIT configuration (one card in left half, one in right half).  
3. [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation to left half]  
4. Note: For K3 (B), observed behavior may differ (right card moved to right half in step 2).  

### Verification
- Check that the right card of the inspected color has moved from the right half to the left half (for K1/R, K2/G) or verify the exception for K3/B.  
- Ensure the left card remains in its original position within the left half.

### Constraints / Guardrails
- Only applicable to SPLIT configurations; does not handle BOTH_LEFT, BOTH_RIGHT, or untested cases.  
- Assumes consistent behavior for K1/R and K2/G; K3/B may have untested exceptions.  

### Output
- A queue where the right card of the inspected color is relocated to the left half (for K1/R, K2/G) or follows the noted exception for K3/B.
