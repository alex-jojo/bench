---
name: state-prediction-r07-h19
description: |
  Skill: Toggle BE Track with K3, Add CE with K1 When AB is Direct
---

### Skill: Toggle BE Track with K3, Add CE with K1 When AB is Direct

**Supported Rules:**
- **K3 (BE):** Toggles the presence of track BE.  
  - *Evidence:*  
    - In **H19-step1**, pressing K3 added BE (from disconnected to direct).  
    - In **H19-step3**, pressing K3 removed BE (from direct to disconnected).  

- **K1 (AB):** Adds track CE **when AB is already direct**.  
  - *Evidence:*  
    - In **H19-step2**, pressing K1 added CE while AB was direct (present).  
    - Later, in **H19-step5**, pressing K1 removed AB (but this may be unrelated to CE, as AB was not present at that step).  

**Unresolved Cases:**
- **K1 (AB):** The effect of pressing K1 when AB is **not direct** (e.g., disconnected) is untested.  
- **K2 (CD):** Pressing K2 in **H19-step4** removed AD, which is unrelated to CD (its inspection pair). This suggests an untested or inconsistent behavior.  

**Applicability:**  
- Use **K3** to toggle BE (add/remove) based on its current state.  
- Use **K1** cautiously: adding CE may depend on AB being direct, but this is not fully validated.  
- Avoid relying on **K2** for predictable edits, as its behavior in this trajectory is ambiguous.  

**Citations:**  
- **H19-step1:** K3 added BE (disconnected → direct).  
- **H19-step3:** K3 removed BE (direct → disconnected).  
- **H19-step2:** K1 added CE (AB was direct).
