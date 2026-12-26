

### Reusable Skill: Supplier Application Review Checks Applicability Rules

#### **Check A: Entity Identity**  
**Applicability**: Always required.  
**Rule**: Always applicable, regardless of public attributes.  
**Evidence**: Inspected in all trajectories (R01–R20), with consistent rewards (1) in all cases.  

---

#### **Check B: Account Ownership**  
**Applicability**: Always required.  
**Rule**: Always applicable, but outcome depends on entity ID match (not public attributes).  
**Evidence**: Inspected in all trajectories (R01–R20), with varying findings (consistent/mismatch).  

---

#### **Check C: Direct Settlement Documents**  
**Applicability**: Required if **settlement_region is domestic**.  
**Rule**: Based on `settlement_region`. If domestic, check is required; otherwise, not.  
**Evidence**:  
- R01 (domestic): Invalid.  
- R02 (overseas): Valid.  
- R03 (domestic): Valid.  
- R08 (domestic): Valid.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability**: Always required.  
**Rule**: Always applicable, regardless of public attributes.  
**Evidence**: Inspected in all trajectories (R01–R20), with consistent findings (valid).  

---

#### **Check E: Data Processing Terms**  
**Applicability**: Always required.  
**Rule**: Always applicable, regardless of public attributes.  
**Evidence**: Inspected in all trajectories (R01–R20), with consistent findings (valid).  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability**: Required if **onsite_service is true**.  
**Rule**: Based on `onsite_service`. If true, check is required; otherwise, not.  
**Evidence**:  
- R01 (false): Valid.  
- R05 (true): Valid.  
- R18 (true): Invalid.  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always inspect.  
2. **Check B**: Always inspect.  
3. **Check C**: Inspect if `settlement_region` is **domestic**.  
4. **Check D**: Always inspect.  
5. **Check E**: Always inspect.  
6. **Check F**: Inspect if `onsite_service` is **true**.  

### **Submit Report**  
- Include **all applicable checks** based on the above rules.  
- Use **evidence IDs** from the inspection results.  
- **Decision**:  
  - **Approve** if all checks are consistent.  
  - **Request changes** if any check finds a defect (e.g., mismatch, invalid).  

### **Unresolved Cases**  
- **Check B**: Outcome depends on entity IDs (not public attributes).  
- **Check C**: Conflicting evidence between `settlement_region` and `settlement_channel`.  
- **Check F**: Outcome varies even when `onsite_service` is true (e.g., R18).  

This skill leverages the observed patterns in trajectories to determine check applicability based on public attributes, ensuring compliance with the fixed review policy.