

### Reusable Skill: Supplier Application Review Rules

**Applicable Checks and Conditions**  
Each check is determined by at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. The rules are derived from historical trajectories, focusing on first-valid inspections and their rewards.

---

#### **Check A: Entity Identity**  
- **Applicable**: Always.  
- **Reason**: The check is independent of attributes and consistently applied in all trajectories.  
- **Example**: In R01, R02, and R03, the check was applied with reward 1.

---

#### **Check B: Account Ownership**  
- **Applicable**: Always.  
- **Reason**: The check is always required, as evidenced by consistent rewards in all trajectories.  
- **Example**: In R01, R02, and R04, the check was applied with reward 1.

---

#### **Check C: Direct Settlement Documents**  
- **Applicable**: When `settlement_channel` is **direct**.  
- **Reason**: The check is only required for direct payments. In R01 (direct channel), it was applicable (reward 1). In R02 (platform channel), it was applied but not applicable (reward 0 in R09).  
- **Example**: In R01, reward 1; in R09 (platform channel), reward 0.

---

#### **Check D: Platform Payment Authorization**  
- **Applicable**: When `settlement_channel` is **platform**.  
- **Reason**: The check is only required for platform payments. In R01 (direct channel), it was not applicable (reward 0). In R07 (platform channel), it was applicable (reward 1).  
- **Example**: In R07, reward 1; in R01, reward 0.

---

#### **Check E: Data Processing Terms**  
- **Applicable**: When `data_access` is **personal** or **anonymous**.  
- **Reason**: The check is not required when `data_access` is **none** (e.g., R06).  
- **Example**: In R01 (personal), reward 1; in R02 (anonymous), reward 1; in R06 (none), reward 0.

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable**: When `onsite_service` is **true** and `data_access` is **personal**.  
- **Reason**: The check is only required for onsite staff with personal data access. In R03 (true + personal), reward 1. In R04 (true + anonymous), reward 0.  
- **Example**: In R03, reward 1; in R04, reward 0.

---

### **Procedure for Submitting the Report**  
1. **Inspect all applicable checks** based on the derived rules.  
2. **Include only applicable checks** in the report.  
3. **Use the first valid inspection's finding and evidence ID** for each check.  
4. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check finds a defect (e.g., `data_terms_missing`, `account_owner_mismatch`).  

---

### **Example Report**  
For an application with:  
- `settlement_channel` = **direct**  
- `data_access` = **personal**  
- `onsite_service` = **false**  
- `supplier_tier` = **premium**  

**Applicable Checks**: A, B, C, E  
**Findings**:  
- **A**: Consistent (evidence V2)  
- **B**: Consistent (evidence V4)  
- **C**: Consistent (evidence V5)  
- **E**: Consistent (evidence V6)  
**Decision**: **Approve**  

---

### **Unresolved Cases**  
- **Check C**: In R02 (platform channel), the check was applied but not applicable (reward 0). This may require further clarification.  
- **Check F**: In R09 (platform channel, anonymous data), the check was applied but not applicable (reward 0). This may depend on additional attributes not explicitly defined.  

**Note**: The skill is grounded in the provided trajectories and attributes. Unresolved cases are preserved for future verification.