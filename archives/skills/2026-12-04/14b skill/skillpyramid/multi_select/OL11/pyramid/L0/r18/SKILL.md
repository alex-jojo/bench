---
name: multi-select-ol11-r18
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules Based on Observations (Episode R18):**

1. **Section `a` (Position & Start Date)**  
   - **Always required** regardless of flags.  
   - *Evidence*: Included in all successful drafts (this case and prior examples).  

2. **Section `b` (Contact Info)**  
   - **Included if `support_requested` is true**.  
   - *Evidence*: `support_requested: true` → section `b` was appended with correct fields.  
   - *Unresolved Alternative*: Could also be triggered by `cross_city_move: true` (not tested here).  

3. **Section `d` (Handover Method & Date)**  
   - **Included if `company_equipment: true`**.  
   - *Evidence*: `company_equipment: true` → section `d` was appended with correct fields.  
   - *Unresolved Alternative*: May depend on other attributes (e.g., `normally_remote`) not tested here.  

4. **Section `f` (Access Slot)**  
   - **Included if `cohort_training: true`**.  
   - *Evidence*: `cohort_training: true` → section `f` was appended with correct fields.  

**Excluded Possibilities (Based on Evidence):**  
- No evidence supports `cross_city_move` or `normally_remote` as triggers for sections `b`, `d`, or `f` in this case.  

**Reservations:**  
- A single example cannot confirm *always/never* rules.  
- Alternative explanations (e.g., `cross_city_move` affecting `b`) remain possible but untested.  

**Actionable Rule:**  
Include sections `a`, `b`, `d`, and `f` when their respective conditions (`support_requested`, `company_equipment`, `cohort_training`) are true, and always include `a`.
