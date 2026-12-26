

### Reusable Skill for Supplier Application Review

#### **Check Applicability Rules**
Each check applies based on the following conditions:

---

**A. Entity Identity**  
**Always required**  
- *Reason*: All applications have a `supplier_name` and credential name to verify. No attribute dependency found.

---

**B. Account Ownership**  
**Always required**  
- *Reason*: Every application has an `applicant_entity_id` and `account_owner_entity_id` to compare. No attribute dependency found.

---

**C. Direct Settlement Documents**  
**Applies when**:  
- `settlement_channel` is **"direct"** **and**  
- `data_access` is **not "none"**  
- *Evidence*:  
  - R01, R02, R04: `direct` + `personal`/`anonymous` → **required** (reward 1).  
  - R03, R05, R06: `platform` or `data_access = "none"` → **not required** (reward 0).  

---

**D. Platform Payment Authorization**  
**Applies when**:  
- `settlement_channel` is **"platform"** **and**  
- `data_access` is **not "none"**  
- *Evidence*:  
  - R05, R07, R13, R14: `platform` + `anonymous`/`personal` → **required** (reward 1).  
  - R01, R02, R04, R10: `direct` or `data_access = "none"` → **not required** (reward 0).  

---

**E. Data Processing Terms**  
**Applies when**:  
- `data_access` is **not "none"**  
- *Evidence*:  
  - R01–R05, R07–R20: `data_access = "personal"`/`"anonymous"` → **required** (reward 1).  
  - R06, R08, R11, R18: `data_access = "none"` → **not required** (reward 0).  

---

**F. Onsite Staff Credentials**  
**Applies when**:  
- `onsite_service` is **true**  
- *Evidence*:  
  - R03, R04, R06, R08, R12, R14–R17, R19, R20: `onsite_service = true` → **required** (reward 1).  
  - R01, R02, R05, R07, R09, R10, R13, R16: `onsite_service = false` → **not required** (reward 0).  

---

### **Procedure for Applying Rules**
1. **Inspect all checks** based on the above conditions.  
2. **Collect findings and evidence IDs** for each applicable check.  
3. **Submit the report** with:  
   - Only applicable checks (based on the rules).  
   - `approve` if all findings are "consistent"; otherwise, `request_changes`.  

---

### **Unresolved Cases**
- **Check D**: Some cases with `platform` + `data_access = "none"` (e.g., R18) show reward 1, but the rule predicts reward 0. Further data needed to confirm if `data_access` is a strict condition.  
- **Check A/B**: No attribute dependency found, but the policy requires checks to depend on at most two attributes. This may indicate an oversight in the training data or a rule not captured here.  

---

### **Example Application**
For an application with:  
- `settlement_channel = "direct"`  
- `data_access = "personal"`  
- `onsite_service = true`  

**Required checks**: A, B, C, E, F  
**Skip**: D (settlement_channel is "direct")  

**Report**: Submit checks A, B, C, E, F with findings and evidence IDs. If all findings are "consistent", approve; else, request changes.