---
name: multi-select-pr10-r15
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicable Checks and Conditions**
From the observed trajectory **R15** (application `P1`), the following checks were **applicable** and **successfully validated**:

1. **Check D: Platform payment authorization**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: The application had `settlement_channel: "platform"` and the check was validated with reward `1`.  
   - **Evidence**: `evidence_id: "V3"` from the inspection.  

2. **Check F: Onsite staff credentials**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: The application had `onsite_service: true` and the check was validated with reward `1`.  
   - **Evidence**: `evidence_id: "V1"` from the inspection.  

3. **Check A: Entity identity**  
   - **Unresolved condition**: The check was validated (`reward: 1`), but no public attribute (e.g., `supplier_tier`, `data_access`) directly links to its applicability.  
   - **Observation**: `supplier_tier: "premium"` and `data_access: "anonymous"` were present, but no clear rule connects them to this check.  

4. **Check B: Account ownership**  
   - **Unresolved condition**: Validated (`reward: 1`), but no public attribute explicitly determines its applicability.  

---

#### **Inapplicable or Unobserved Checks**
- **Check C: Direct settlement documents**  
  - **Not applicable in this case**: `settlement_channel: "platform"` (not `direct`).  
  - **Untested possibility**: Could apply if `settlement_channel: "direct"` (e.g., in a different application).  

- **Check E: Data processing terms**  
  - **Not applicable in this case**: `data_access: "anonymous"` (not `personal`).  
  - **Untested possibility**: Could apply if `data_access: "personal"` (e.g., in a different application).  

---

#### **Policy Constraints**
- **Each check depends on at most two public attributes** (e.g., `settlement_channel`, `onsite_service`).  
- **No single example establishes universal rules** (e.g., `supplier_tier: "premium"` does not definitively trigger checks A/B).  
- **Material validity and process reward are separate**: A defective material (e.g., invalid credential) can still earn a reward `1` if the check is applicable.  

---

#### **Procedure for Future Applications**
1. **Inspect checks D and F** if:  
   - `settlement_channel: "platform"` → Check D.  
   - `onsite_service: true` → Check F.  

2. **Inspect checks C and E** if:  
   - `settlement_channel: "direct"` → Check C.  
   - `data_access: "personal"` → Check E.  

3. **Inspect checks A and B** if:  
   - `supplier_tier: "premium"` (unresolved, but observed in this case).  

4. **Submit a report** with only applicable checks, their findings, and evidence IDs. Use `approve` if all applicable checks are valid; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No clear attribute rule derived from this example. Requires more data to confirm dependencies (e.g., `supplier_tier`, `data_access`).  
- **Check E**: Could apply in cases with `data_access: "personal"` (untested).  
- **Check C**: Could apply in cases with `settlement_channel: "direct"` (untested).  

**Cite**: Trajectory R15, steps 1–5 (application `P1`).
