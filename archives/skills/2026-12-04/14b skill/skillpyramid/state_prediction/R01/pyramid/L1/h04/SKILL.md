---
name: state-prediction-r01-h04
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observations from Trajectory H04:**

- **K1 (AB):**  
  - Pressing K1 toggles the **AB** track.  
    - *Step 4:* Before `AB` was present; after, it was removed.  
    - *Consistent with*: [reuse skill: toggle-inspection-pair-track | when: button press K1 | provides: toggle direct AB track]

- **K3 (BE):**  
  - Pressing K3 toggles the **BE** track.  
    - *Step 5:* Before `BE` was absent; after, it was added.  
    - *Step 2:* Before `BE` was absent; after, it was removed.  
    - *Note*: State-dependent outcomes align with [reuse skill: toggle-inspection-pair-track | when: button press K3 | provides: toggle direct BE track].

- **K2 (CD):**  
  - **Inconsistent effects**:  
    - *Step 1:* Pressing K2 (CD) added **BC** (not CD).  
    - *Step 3:* Pressing K2 (CD) added **AD** (not CD).  
    - *Unresolved*: No clear rule for K2; effects depend on unobserved factors or data inconsistencies.  

**Supported Rules:**  
- **K1** reliably toggles **AB** via [reuse skill: toggle-inspection-pair-track | when: button press K1 | provides: toggle direct AB track].  
- **K3** toggles **BE** (direct) via [reuse skill: toggle-inspection-pair-track | when: button press K3 | provides: toggle direct BE track], with state-dependent outcomes.  

**Unresolved Cases:**  
- **K2** has no consistent rule based on the trajectory. Observed changes (e.g., adding BC or AD) do not align with inspection pair **CD**. This suggests:  
  - A data inconsistency (e.g., mislabeled inspection pair).  
  - An untested possibility that K2 modifies other tracks under specific conditions.  

**Conclusion:**  
- Use **K1** to toggle **AB** via [reuse skill: toggle-inspection-pair-track | when: button press K1 | provides: toggle direct AB track].  
- Use **K3** to toggle **BE** (direct) via [reuse skill: toggle-inspection-pair-track | when: button press K3 | provides: toggle direct BE track], noting state-dependent behavior.  
- **Avoid relying on K2** without further evidence.  

*Cited Trajectory:* H04 (Steps 1–5).
