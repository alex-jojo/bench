---
name: state-prediction-r11-h14
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Supported Rules:**

- **K1 (AB):**  
  - If **A and B are directly connected** (direct), pressing K1 **removes AB** (Observed in H14 step 1).  
  - If **A and B are disconnected**, pressing K1 **adds BE** (Observed in H14 steps 6 and 8).  

- **K2 (CD):**  
  - If **C and D are disconnected**, pressing K2 **adds CD** (Observed in H14 steps 3 and 7).  
  - If **C and D are directly connected**, pressing K2 **removes a track connected to D** (e.g., AD in H14 step 4).  

- **K3 (BE):**  
  - If **B and E are disconnected**, pressing K3 **adds AE** (Observed in H14 step 2).  
  - If **B and E are indirectly connected**, pressing K3 **removes CD** (Observed in H14 step 5).  

**Unresolved Cases:**  
- K2’s behavior when **C and D are indirectly connected** is untested (no evidence in the trajectory).  
- K3’s behavior when **B and E are directly connected** is untested.  
- K1’s behavior when **A and B are indirectly connected** (e.g., step 8) adds BE, but it’s unclear if this is a general rule or an anomaly.  

**Key Observations:**  
- The edit target depends on the **inspection pair’s relationship** (direct/indirect/disconnected) and may involve **non-inspection-pair tracks** (e.g., K2 removing AD in step 4).  
- Trajectory H14 confirms K1 and K2 rules for direct/disconnected states, but K3’s behavior is less consistent.  

**Limitations:**  
- A single example (e.g., step 2 for K3) cannot confirm an always/never rule.  
- The rule for K2 when **C and D are indirectly connected** remains untested.
