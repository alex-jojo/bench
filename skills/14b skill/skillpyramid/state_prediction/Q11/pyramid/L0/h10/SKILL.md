---
name: state-prediction-q11-h10
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Observed Rules:**
- **K2 (G) when SPLIT:** Moves the right G card to the end of the queue.  
  *Evidence:* In H10 Step 1, G85 (position 4) moved to position 6 after K2 was pressed when G cards were split (positions 1 and 4).  

- **K1 (R) when BOTH_LEFT:** Triggers a swap of B cards in positions 4 and 6.  
  *Evidence:* In H10 Steps 2 and 3, pressing K1 (R) when R cards were in positions 2 and 3 caused B90 and B54 to swap positions 4 and 6.  

- **K3 (B) when BOTH_RIGHT:** Swaps one B card with a card in the left half (position 3).  
  *Evidence:* In H10 Step 4, pressing K3 (B) when B cards were in positions 5 and 6 caused B90 (position 5) to move to position 3, and R93 (position 3) to move to position 6.  

**Unresolved Cases:**
- **K3 (B) when SPLIT:** No consistent rule is observed. In H10 Steps 5–6, pressing K3 when B cards were split (positions 2 and 4) caused multiple swaps (e.g., B90 to position 6, G85 to position 2), but the pattern is unclear.  
- **K1 (R) when SPLIT:** No evidence yet. The trajectory does not include a case where R cards were split and K1 was pressed.  
- **K2 (G) when BOTH_LEFT or BOTH_RIGHT:** Not tested in this trajectory.  

**Applicability:**  
Use the observed rules for K2 (split G) and K1 (B swap when R is in left). Avoid assuming K3’s behavior for split B cards until more data is available.  

**Trajectory Cited:** H10 (Steps 1–6).
