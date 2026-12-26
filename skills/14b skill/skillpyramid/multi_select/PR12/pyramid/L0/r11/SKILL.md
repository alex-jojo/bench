---
name: multi-select-pr12-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
1. **Check E (Data processing terms)** applies **when `data_access` is "personal"**.  
   - *Observation*: In trajectory R11, `data_access: personal` triggered a valid inspection (reward=1) confirming terms were present.  
   - *Evidence*: `E` was inspected and found "consistent" with `data_access: personal` in the application.

2. **Check F (Onsite staff credentials)** applies **when `onsite_service` is true**.  
   - *Observation*: In trajectory R11, `onsite_service: true` triggered a valid inspection (reward=1), revealing a qualification defect.  
   - *Evidence*: `F` was inspected and found "onsite_qualification_invalid" with `onsite_service: true`.

3. **Check A (Entity identity)** and **Check B (Account ownership)** may apply **when `data_access` is "personal"**.  
   - *Observation*: Both checks were inspected (reward=1) in R11 under `data_access: personal`, but no explicit attribute dependency was confirmed.  
   - *Note*: These checks may depend on other attributes (e.g., `supplier_tier` or `settlement_region`), but insufficient data exists to confirm.

---

#### **Untested Possibilities**
- **Check C (Direct settlement documents)** and **Check D (Platform payment authorization)**:  
  - *No inspection occurred* in R11. Their applicability remains untested.  
  - *Hypothetical dependencies*:  
    - **Check C** might apply when `settlement_channel: direct` and `settlement_region: domestic`.  
    - **Check D** might apply when `settlement_channel: platform` (as in R11), but this is speculative.  

- **Check A/B** under non-"personal" `data_access`:  
  - No data exists to confirm if these checks are required when `data_access` is "anonymous" or "none".

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (e.g., `data_access` + `onsite_service`).  
- **No single example confirms universal rules** (e.g., `data_access: personal` always triggers `E` and `F`).

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `data_access: personal`, inspect **A, B, E**.  
   - If `onsite_service: true`, inspect **F**.  
   - If `settlement_channel: direct`, inspect **C**.  
   - If `settlement_channel: platform`, inspect **D**.  

2. **Submit report**:  
   - Include only applicable checks (based on observations).  
   - Use findings and evidence IDs from valid inspections.  
   - If any finding is defective (e.g., `F: onsite_qualification_invalid`), decide `request_changes`.  

---

#### **Caveats**
- **Unresolved dependencies**: A/B checks may depend on other attributes (e.g., `supplier_tier`).  
- **No evidence** for `C` or `D` in R11; their rules remain speculative.  
- **Single example limits generalization**: R11’s `data_access: personal` and `onsite_service: true` do not prove universal applicability.  

**Trajectory Reference**: R11 (steps 1–5) confirms `E` and `F` under `data_access: personal` and `onsite_service: true`.
