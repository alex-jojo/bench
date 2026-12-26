---
name: state-prediction-q04-h06
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

1. **K1 (Red) - BOTH_LEFT:**  
   When both red cards are in the front half (positions 1–3), pressing **K1** rotates the back half (positions 4–6) **left by one**.  
   - *Evidence:*  
     - **H06-step1:** Initial back half `[G44, B65, B34]` → `[B65, B34, G44]` (left rotation).  
     - **H06-step2:** Back half `[B65, B34, G44]` → `[B34, G44, B65]` (another left rotation).  

2. **K3 (Blue) - SPLIT:**  
   When blue cards are split (one in front, one in back), pressing **K3** swaps the green cards in positions 4 and 6.  
   - *Evidence:*  
     - **H06-step4:** Green cards `[G5, G44]` in positions 4 and 6 → swapped to `[G44, G5]`.  

**Unresolved Cases:**

- **K2 (Green) - BOTH_RIGHT:**  
  Pressing **K2** when both green cards are in the back half (positions 4–6) shows inconsistent behavior:  
  - **H06-step3:** No change (same queue before/after).  
  - **H06-step5:** Front half rotated left (e.g., `[R82, R18, B34]` → `[G44, R82, R18]`), and back half adjusted (e.g., `B34` moved from position 3 to 4).  
  - *Possibility:* The rule depends on additional factors (e.g., positions of other colors) or may require more data to confirm.  

**Applicability:**  
- Use **K1** to rotate the back half left when red is in the front.  
- Use **K3** to swap green cards when blue is split.  
- Avoid assuming **K2** behavior for BOTH_RIGHT until further evidence is available.  

**Unresolved:**  
- **K2**'s effect when green is in the back remains ambiguous.
