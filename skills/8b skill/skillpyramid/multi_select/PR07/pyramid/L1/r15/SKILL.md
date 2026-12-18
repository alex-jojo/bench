---
name: multi-select-pr07-r15
description: |
  Supplier Application Check Applicability Rules with Reused Mandatory Checks
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity identity)**  
   - **Always required** (observed in trajectory R15, reward 1).  
   - *Unresolved*: No attribute dependency explicitly noted, but the check was applied regardless of other attributes.  

2. **Check B (Account Ownership)**  
   - **Always required** (observed in trajectory R15, reward 1).  
   - *Unresolved*: No attribute dependency explicitly noted, but the check was applied regardless of other attributes.  

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel == "direct"`** (observed in trajectory R15, reward 1).  
   - *Ruled out*: Not applicable if `settlement_channel == "platform"` (e.g., check D).  

4. **Check D (Platform payment authorization)**  
   - **Required if `settlement_channel == "platform"`** (untested possibility).  
   - *Evidence rules out*: Not applicable in trajectory R15 (`settlement_channel == "direct"`, reward 0).  

5. **Check E (Data processing terms)**  
   - **Required if `data_access == "personal"`** (observed in trajectory R15, reward 1).  
   - *Unresolved*: Could also depend on other attributes (e.g., `supplier_tier`), but no evidence provided.  

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service == true`** (observed in trajectory R15, reward 1).  
   - *Unresolved*: Could also depend on other attributes (e.g., `supplier_tier`), but no evidence provided.  

---

#### **Key Observations**
- **Trajectory R15** (application `P1`):  
  - `settlement_channel == "direct"` → Check C applied (reward 1), Check D not applicable (reward 0).  
  - `onsite_service == true` → Check F applied (reward 1).  
  - `data_access == "personal"` → Check E applied (reward 1).  
  - Checks A and B applied regardless of attributes (reward 1).  

- **Unresolved Cases**:  
  - Check D’s dependency on `settlement_channel == "platform"` is untested.  
  - Checks A and B may have hidden attribute dependencies (e.g., `supplier_tier`), but no evidence provided.  

---

#### **Procedure for Applying Rules**
1. **[reuse skill: always-required-checks | when: entity verification needed | provides: A and B checks]**  
   - Delegates to the shared skill for mandatory checks.  

2. **Check C**: Apply if `settlement_channel == "direct"`.  
3. **Check D**: Apply if `settlement_channel == "platform"` (untested, but evidence rules it out in this case).  
4. **Check E**: Apply if `data_access == "personal"`.  
5. **Check F**: Apply if `onsite_service == true`.  

**Final Decision**:  
- Submit `approve` if all applicable checks pass.  
- Submit `request_changes` if any applicable check has a defective finding.  

**Citations**:  
- Trajectory R15, steps 1–7 (check applicability and rewards).  
- Policy: Each check depends on at most two attributes, independent of other checks.  

**Note**: This skill is provisional and may require refinement with additional trajectories.
