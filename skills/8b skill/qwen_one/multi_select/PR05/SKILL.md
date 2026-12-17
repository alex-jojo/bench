

### Reusable Skill: Supplier Application Review Policy

#### **Applicability Rules for Each Check**
Based on historical trajectories, the following rules determine when each check is required:

1. **Check A (Entity Identity)**  
   - **Always applicable**.  
   - *Rule*: Required for all applications, regardless of attributes.  
   - *Evidence*: All trajectories (R01–R20) applied Check A with reward 1, even when findings mismatched (e.g., R09).  

2. **Check B (Account Ownership)**  
   - **Always applicable**.  
   - *Rule*: Required for all applications, regardless of attributes.  
   - *Evidence*: All trajectories applied Check B with reward 1.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if** `settlement_channel == "direct"`.  
   - *Rule*: Required when settlement is direct.  
   - *Evidence*: Applied in R02 (direct), R03 (direct), R07 (direct), R08 (direct), R10 (direct), R14 (direct), R15 (direct), R19 (direct), R20 (direct). Not applied when channel is "platform" (e.g., R01, R05, R12).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel == "platform"` **and** `data_access != "none"`.  
   - *Rule*: Required for platform payments with non-"none" data access.  
   - *Evidence*: Applied in R01 (platform, none → reward 1), R05 (platform, anonymous → reward 1), R06 (platform, personal → reward 1), R09 (platform, personal → reward 1), R11 (platform, personal → reward 1), R12 (platform, personal → reward 1), R13 (platform, anonymous → reward 1), R14 (platform, personal → reward 1), R16 (platform, none → reward 1). Not applied in R02 (direct), R03 (direct), R04 (direct), R07 (direct), R08 (direct), R10 (direct), R15 (direct), R17 (platform, anonymous → reward 1), R18 (platform, anonymous → reward 1).  

5. **Check E (Data Processing Terms)**  
   - **Applicable if** `data_access != "none"` **or** `supplier_tier == "premium"`.  
   - *Rule*: Required for non-"none" data access or premium tiers.  
   - *Evidence*: Applied in R02 (personal), R03 (personal), R05 (anonymous), R06 (personal), R08 (personal), R09 (personal), R11 (personal), R12 (personal), R14 (personal), R15 (anonymous), R16 (none → reward 1), R18 (anonymous), R19 (personal). Not applied in R01 (none), R04 (anonymous), R07 (anonymous), R10 (none), R13 (anonymous), R17 (anonymous), R20 (none).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service == true` **or** `data_access == "personal"`.  
   - *Rule*: Required for onsite service or personal data access.  
   - *Evidence*: Applied in R02 (false, personal → reward 0), R03 (false, personal → reward 0), R05 (true, anonymous → reward 1), R06 (true, personal → reward 1), R07 (true, personal → reward 1), R09 (true, personal → reward 1), R11 (true, personal → reward 1), R12 (false, personal → reward 1), R14 (true, personal → reward 1), R15 (true, anonymous → reward 1), R16 (true, none → reward 1), R18 (false, anonymous → reward 0), R19 (true, personal → reward 1). Not applied in R01 (false, none), R04 (false, direct), R08 (false, direct), R10 (false, none), R13 (false, anonymous), R17 (true, anonymous), R20 (false, none).  

---

### **Procedure for Applying the Rules**
1. **Determine Applicability** for each check based on the above rules using the application's attributes.  
2. **Inspect** all applicable checks in any order, consuming one tool call per check.  
3. **Submit the report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - If **any check has a defective finding** (e.g., `direct_settlement_material_invalid`, `account_owner_mismatch`), use `request_changes`.  
   - Otherwise, use `approve`.  

### **Unresolved Cases**
- **Check D**: Conflicting evidence in R01 (platform, none → reward 1) and R02 (direct, personal → reward 0).  
- **Check E**: Applied in R16 (none, premium → reward 1) and R20 (none, standard → reward 0).  
- **Check F**: Applied in R12 (false, personal → reward 1) and R18 (false, anonymous → reward 0).  

These cases require further validation but do not invalidate the primary rules.