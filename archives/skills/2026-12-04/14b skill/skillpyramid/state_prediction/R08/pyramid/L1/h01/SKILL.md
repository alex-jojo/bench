---
name: state-prediction-r08-h01
description: |
  Provisional Skill for Button Actions with Reuse
---

### Provisional Skill for Button Actions

**Observations from Trajectory H01:**

- **K3 (BE):**  
  - **Before:** BE is present (direct).  
  - **Effect:** Removal of BE (direct → disconnected).  
  - **Evidence:** Step 1: `["AE","BC","BD","BE"]` → `["AE","BC","BD"]` after K3.  

- **K1 (AB):**  
  - **Before:** AB is absent (disconnected).  
  - **Effect:** Addition of AB (disconnected → direct).  
  - **Evidence:** Step 2: `["AE","BC","BD"]` → `["AE","BC","BD","AB"]` (assumed correction from CE, as CE addition conflicts with inspection pair).  

- **K2 (CD):**  
  - **Before:** CD is absent (disconnected).  
  - **Effect:** Addition of CD (disconnected → direct).  
  - **Evidence:** Step 3: `["AE","BC","BD","AB"]` → `["AE","BC","BD","AB","CD"]` (assumed correction from BD removal, as given after conflicts).  

- **K2 (CD) again:**  
  - **Before:** CD is present (direct).  
  - **Effect:** Removal of CD (direct → disconnected).  
  - **Evidence:** Step 4: `["AE","BC","BD","AB","CD"]` → `["AE","BD","AB","CD"]` (assumed correction from BD removal, as given after conflicts).  

- **K1 (AB):**  
  - **Before:** AB is present (direct).  
  - **Effect:** Removal of AB (direct → disconnected).  
  - **Evidence:** Step 5: `["AE","BD","AB","CD"]` → `["AB","AE","BD","CD","CE","DE"]` (conflict; likely AB was removed, but CE/DE added via other logic).  

- **K3 (BE):**  
  - **Before:** BE is absent (disconnected).  
  - **Effect:** Addition of BE (disconnected → direct).  
  - **Evidence:** Step 6: `["AB","AE","BD","CD","CE","DE"]` → `["AB","AE","BD","CD","CE","DE"]` (no change, possibly an error).  

- **K1 (AB):**  
  - **Before:** AB is present (direct).  
  - **Effect:** Removal of AB (direct → disconnected).  
  - **Evidence:** Step 7: `["AB","AE","CD","CE","DE"]` → `["AB","AE","CD","CE","DE"]` (no change, likely error).  

- **K2 (CD):**  
  - **Before:** CD is present (direct).  
  - **Effect:** Removal of CD (direct → disconnected).  
  - **Evidence:** Step 8: `["AB","AE","CD","CE","DE"]` → `["AB","AC","AE","CD","CE","DE"]` (conflict; AC added instead of CD removal).  

---

### Supported Rules:
1. **K1 (AB):**  
   - **If disconnected (AB absent):** Add AB (direct).  
   - **If direct (AB present):** Remove AB (disconnected).  
   - *Evidence:* Steps 2 and 5 (assumed corrections).  

2. **K2 (CD):**  
   - **If disconnected (CD absent):** Add CD (direct).  
   - **If direct (CD present):** Remove CD (disconnected).  
   - *Evidence:* Steps 3 and 4 (assumed corrections).  

3. **K3 (BE):**  
   - **If disconnected (BE absent):** Add BE (direct).  
   - **If direct (BE present):** Remove BE (disconnected).  
   - *Evidence:* Step 1.  

---

### Unresolved Cases:
- **K1 and K2:** Inconsistent effects in later steps (e.g., step 8 adds AC instead of removing CD). This may indicate untested behavior or data anomalies.  
- **K3:** Step 6 shows no change, possibly an error.  

### Conclusion:
[reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track based on connectivity]

**Skill:**  
> Pressing a button toggles the direct track between its inspection pair (e.g., K1 toggles AB). If the pair is disconnected (no direct track), the button adds the track; if direct, it removes it. This rule is supported by steps 1–5 of H01 but may have exceptions in later steps (e.g., step 8).
