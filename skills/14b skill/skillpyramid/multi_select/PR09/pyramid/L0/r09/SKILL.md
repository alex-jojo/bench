---
name: multi-select-pr09-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicable Rules from Observed Trajectory (R09)
1. **Check C (Direct settlement documents)**  
   - **Applicability Condition**: `settlement_channel == "direct"`  
   - **Observation**: In R09, the application had `settlement_channel: "direct"`, and the check was applied (reward 1). The material was invalid, but the check's applicability is confirmed.  
   - **Evidence**: Step 4 (observation.reward: 1).

2. **Check F (Onsite staff credentials)**  
   - **Applicability Condition**: `onsite_service == true`  
   - **Observation**: In R09, the application had `onsite_service: true`, and the check was applied (reward 1).  
   - **Evidence**: Step 3 (observation.reward: 1).

#### Unresolved Conditions (Need More Data)
- **Checks A (Entity identity), B (Account ownership), D (Platform payment authorization), E (Data processing terms)**:  
  - **No attribute dependency inferred** from R09. These checks were applied in this case, but their applicability does not align with any of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) based on this single example.  
  - **Possibility**: They may be **always required**, or their conditions may involve combinations of attributes not observed here.  
  - **Untested**: No evidence rules out their dependency on attributes like `supplier_tier` or `data_access`.

#### Procedure for Future Applications
1. **Apply Check C** if `settlement_channel == "direct"`.  
2. **Apply Check F** if `onsite_service == true`.  
3. **For other checks (A, B, D, E)**:  
   - Include them in the report **unless** new evidence rules out their applicability.  
   - Do not assume they are always required; further examples are needed to confirm their conditions.  

#### Notes
- A single trajectory cannot establish universal rules (e.g., "always required" or "never required").  
- Trajectory R09 confirms conditions for **C** and **F** but leaves **A, B, D, E** unresolved.  
- Use `inspect` for all checks unless evidence explicitly rules them out.  

**Cite**: Trajectory R09, steps 3–4 (checks F and C), and step reward guide.
