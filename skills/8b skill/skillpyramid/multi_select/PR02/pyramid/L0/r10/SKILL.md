---
name: multi-select-pr02-r10
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable Always**: The check was successfully inspected (reward 1) and found consistent. No attribute dependencies observed.  
   - **Evidence**: Trajectory R10, Step 2.  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account Ownership)**  
   - **Applicable Always**: The check was inspected (reward 1) and found consistent. No attribute dependencies observed.  
   - **Evidence**: Trajectory R10, Step 3.  
   - **Unresolved**: No counterexamples in this trajectory.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable When**: `settlement_channel == "direct"` (observed in R10).  
   - **Evidence**: Trajectory R10, `settlement_channel` is "direct" but check C was not inspected.  
   - **Unresolved**: No explicit rule in this trajectory; may require further data.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable When**: `settlement_channel == "platform"` (reward 0 in R10, where `settlement_channel` was "direct").  
   - **Evidence**: Trajectory R10, Step 1 (reward 0 for D).  
   - **Unresolved**: No cases where `settlement_channel == "platform"` are observed.  

5. **Check E (Data Processing Terms)**  
   - **Applicable When**: `data_access == "personal"` (untested; no observations in this trajectory).  
   - **Unresolved**: No evidence to confirm or rule out.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable When**: `onsite_service == true` (untested; `onsite_service` is false in R10).  
   - **Unresolved**: No evidence to confirm or rule out.  

---

#### **Procedure for Applying Rules**  
1. **Identify Attributes**: Extract `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Always include **A** and **B**.  
   - Include **C** if `settlement_channel == "direct"`.  
   - Include **D** if `settlement_channel == "platform"`.  
   - Include **E** if `data_access == "personal"`.  
   - Include **F** if `onsite_service == true`.  
3. **Inspect Checks**: Perform inspections in any order, prioritizing checks with clear rules (e.g., A, B, C).  
4. **Submit Report**:  
   - Use `submit_report` with all applicable checks, their findings, and evidence IDs.  
   - Decide `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**  
- **Check C**: Requires confirmation if `settlement_channel == "direct"` always triggers it.  
- **Checks E and F**: No data to determine dependencies.  
- **Check D**: No cases where `settlement_channel == "platform"` are observed, so applicability remains untested.  

#### **Citations**  
- Trajectory R10, Step 1: Check D reward 0 (non-applicable for `settlement_channel == "direct"`).  
- Trajectory R10, Steps 2–3: Checks A and B always applicable.  

This skill is provisional and requires further validation with additional trajectories to resolve unresolved cases.
