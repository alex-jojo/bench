---
name: state-prediction-r12-h05
description: |
  Provisional Skill for Button K3 (BE) with CD Track Toggle Reuse
---

### Provisional Skill for Button K3 (BE)

**Observed Rules:**
- **When the inspection pair (BE) is *direct* (track BE exists):**  
  The button **adds a track** connected to **B** or **E**.  
  *Evidence:* In trajectory H05, step 1: BE is direct, and AD (connected to A, which is connected to B) is added.  

- **When the inspection pair (BE) is *indirect* (connected via other stations):**  
  The button **removes a track** in the indirect path between B and E.  
  *Evidence:* In trajectory H05, step 3: B-E are indirectly connected via C (B-C-E), and CE is removed.  

- **When the inspection pair (BE) is *disconnected* (no route exists):**  
  The button **adds a track** connected to **B** or **E**.  
  *Evidence:* In trajectory H05, step 5: B-E are disconnected, and BD (connected to B) is added.  

**Unresolved Cases:**  
- The exact choice of track added or removed (e.g., AD vs. BD) is not fully determined by the relationship alone. Alternative explanations exist (e.g., proximity to other tracks).  
- No evidence rules out that the button might target other tracks in different states.  

**Applicability:**  
This rule applies to the current instance (button K3, inspection pair BE) based on the observed trajectory H05. Future states must be tested to confirm consistency.

## Reuse Reference
```text
[reuse skill: toggle-cd-track | when: K2 button press | provides: CD track toggle based on connectivity]
