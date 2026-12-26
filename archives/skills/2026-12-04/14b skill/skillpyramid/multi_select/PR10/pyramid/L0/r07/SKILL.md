---
name: multi-select-pr10-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules (from Trajectory R07)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R07, `settlement_channel` was `direct`, and the check was applied successfully.  
   - **Evidence**: `observation.reward == 1` for the first inspection of C.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R07, `onsite_service` was `true`, and the check was applied successfully.  
   - **Evidence**: `observation.reward == 1` for the first inspection of F.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R07, `data_access` was `personal`, and the check was applied successfully.  
   - **Evidence**: `observation.reward == 1` for the first inspection of E.  

4. **Check A (Entity identity)**  
   - **Unresolved condition**: No clear attribute dependency inferred from this trajectory.  
   - **Observation**: Applied in R07, but no attribute (e.g., `supplier_tier`, `data_access`) was explicitly tied to its applicability.  
   - **Possibility**: May apply universally or depend on unobserved attributes (e.g., `supplier_tier == "premium"`).  

---

#### **Untested Possibilities vs. Ruled-Out Cases**

- **Untested Possibilities**:  
  - Check B (Account ownership) and D (Platform payment authorization) were **not inspected** in R07.  
  - Check A’s dependency on attributes remains **unresolved** (e.g., could depend on `supplier_tier` or `data_access`).  

- **Ruled-Out Cases**:  
  - **Check D** does not apply when `settlement_channel == "direct"` (R07’s context).  
  - **Check B** was not triggered in this scenario, but its conditions (e.g., `supplier_tier`, `data_access`) are untested.  

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "direct"`, inspect **C**.  
   - If `onsite_service == true`, inspect **F**.  
   - If `data_access == "personal"`, inspect **E**.  
   - If `supplier_tier == "premium"` or `data_access == "personal"`, consider inspecting **A** (tentative).  

2. **Submit report**:  
   - Include findings for applicable checks (e.g., C, E, F in R07).  
   - Use `decision: "approve"` if all findings are consistent; otherwise, `request_changes`.  

3. **Reserve calls**:  
   - Use remaining calls to inspect untested checks (e.g., B, D) if attributes suggest applicability.  

---

#### **Limitations**  
- A single trajectory cannot confirm universal rules (e.g., Check A’s conditions).  
- Uninspected checks (B, D) may apply under unobserved attribute combinations.  

**Cite**: Trajectory R07 (steps 1–5) for observed conditions.
