---
name: multi-select-pr06-r18
description: |
  Provisional Skill: Supplier Application Review Policy Inference
---

### Provisional Skill: Supplier Application Review Policy Inference

#### Observed Applicability Rules (from Trajectory R18)
1. **Check C (Direct settlement documents)** applies **only when** `settlement_channel == "direct"`.  
   - *Evidence*: In R18, `settlement_channel` was "direct" and the check was applicable (reward=1).  
   - *Untested possibility*: Could also apply if `settlement_region == "domestic"` (not observed here).  
   - *Ruled out*: Does not apply when `settlement_channel == "platform"` (e.g., check D in this case).  

2. **Check D (Platform payment authorization)** applies **only when** `settlement_channel == "platform"`.  
   - *Evidence*: In R18, `settlement_channel` was "direct" and the check was inapplicable (reward=0).  
   - *Untested possibility*: May apply for "platform" settlements (not observed here).  
   - *Ruled out*: Does not apply when `settlement_channel == "direct"` (as in R18).  

3. **Check A (Entity identity)** and **Check B (Account ownership)**:  
   - *Observation*: Both were applicable in R18 (reward=1), but their conditions are **unresolved**.  
   - *Possible dependencies*: May depend on attributes not present in this example (e.g., `supplier_name` vs. `credential_name` for A, or `entity_id` matches for B).  
   - *Alternative explanation*: These checks might be **always required**, but this cannot be confirmed from a single example.  

4. **Check E (Data processing terms)** and **Check F (Onsite staff credentials)**:  
   - *Observation*: Not inspected in R18.  
   - *Possible dependencies*:  
     - E might depend on `data_access` (e.g., "personal" or "anonymous").  
     - F might depend on `onsite_service == true`.  
   - *Untested possibility*: Could apply in scenarios with `data_access != "none"` or `onsite_service == true`.  

---

#### Procedure for Future Applications
1. **Inspect checks based on observed conditions**:  
   - Run **Check C** if `settlement_channel == "direct"`.  
   - Run **Check D** if `settlement_channel == "platform"`.  
   - For **Check A** and **B**, inspect them **always** (as they were applicable here) unless further evidence suggests otherwise.  
   - For **Check E** and **F**, inspect them if:  
     - E: `data_access != "none"` (e.g., "anonymous" or "personal").  
     - F: `onsite_service == true`.  

2. **Submit report**:  
   - Include only checks with observed applicability (e.g., C in R18).  
   - Use findings and evidence IDs from inspections.  
   - Decide `approve` if all applicable checks are "consistent"; otherwise, `request_changes`.  

---

#### Limitations and Unresolved Cases
- **Single-example constraints**: Rules for A, B, E, and F are **unconfirmed** and may require additional data.  
- **No evidence** for interactions between attributes (e.g., `settlement_region` and `settlement_channel`).  
- **No evidence** that checks A/B are conditional on any attributes (e.g., `supplier_tier`).  

> *Cite*: Trajectory R18 (steps 1–5) establishes conditions for C and D. Other checks remain unresolved due to insufficient data.
