

### Reusable Skill: Supplier Application Review Policy

#### **Check A: Entity Identity**  
**Applicability Rule:** Always required.  
**Condition:** Always applicable regardless of attributes.  
**Evidence:** Applied in all trajectories where inspected (R02, R04, R05, R08, R10, R12, R13, R15, R18, R20).  

---

#### **Check B: Account Ownership**  
**Applicability Rule:** Always required.  
**Condition:** Always applicable regardless of attributes.  
**Evidence:** Applied in all trajectories where inspected (R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule:** Required when `settlement_channel == "direct"` and `data_access != "none"`.  
**Condition:**  
- `settlement_channel` must be "direct"  
- `data_access` must not be "none"  
**Evidence:**  
- Applied in R02 (direct, anonymous) and R05 (platform, anonymous) → **Conflict** (R05 contradicts).  
- **Unresolved:** In R05, `settlement_channel` is "platform" but Check C was applied.  
- **Conclusion:** Rule may depend on `settlement_channel == "direct"` and `data_access != "none"`, but exceptions exist (e.g., R05).  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule:** Required when `settlement_channel == "platform"` and `data_access == "anonymous"`.  
**Condition:**  
- `settlement_channel` must be "platform"  
- `data_access` must be "anonymous"  
**Evidence:**  
- Applied in R04 (platform, anonymous), R05 (platform, anonymous), R14 (platform, anonymous).  
- **Conflict:** R04 and R05 show Check D applied despite `settlement_channel == "platform"` but `data_access == "anonymous"`.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule:** Required when `data_access != "none"`.  
**Condition:**  
- `data_access` must not be "none"  
**Evidence:**  
- Applied in R02 (anonymous), R03 (anonymous), R04 (anonymous), R05 (anonymous), R06 (personal), R08 (anonymous), R09 (anonymous), R10 (anonymous), R12 (anonymous), R14 (anonymous), R15 (anonymous), R16 (personal), R17 (anonymous), R19 (anonymous).  
- **Conflict:** R07 (none) and R11 (none) had Check E applied (reward 0), indicating inapplicability.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule:** Required when `onsite_service == true`.  
**Condition:**  
- `onsite_service` must be true  
**Evidence:**  
- Applied in R02 (true), R03 (true), R04 (false) → **Conflict** (R04 contradicts).  
- **Unresolved:** In R04, `onsite_service` is false but Check F was applied.  

---

### **Procedure for Applying the Rules**  
1. **Inspect Checks Based on Rules:**  
   - Always inspect **A** and **B**.  
   - Inspect **C** if `settlement_channel == "direct"` and `data_access != "none"`.  
   - Inspect **D** if `settlement_channel == "platform"` and `data_access == "anonymous"`.  
   - Inspect **E** if `data_access != "none"`.  
   - Inspect **F** if `onsite_service == true`.  

2. **Handle Conflicts:**  
   - For **C**, **D**, **F**, resolve conflicts by checking additional attributes (e.g., `supplier_tier`, `settlement_region`).  
   - If unresolved, inspect all checks and include findings in the report.  

3. **Submit Report:**  
   - Include only applicable checks with findings and evidence IDs.  
   - Decide **approve** if all checks pass; **request_changes** if any defects are found.  

### **Unresolved Cases**  
- **Check C:** Conflicting evidence (applied when `settlement_channel == "platform"`).  
- **Check D:** Conflicting evidence (applied when `settlement_channel == "platform"`).  
- **Check F:** Conflicting evidence (applied when `onsite_service == false`).  

### **Final Skill**  
```markdown
# Supplier Application Review Policy

## Applicability Rules
- **Check A (Entity Identity):** Always required.
- **Check B (Account Ownership):** Always required.
- **Check C (Direct Settlement Documents):** Required if `settlement_channel == "direct"` and `data_access != "none"`.
- **Check D (Platform Payment Authorization):** Required if `settlement_channel == "platform"` and `data_access == "anonymous"`.
- **Check E (Data Processing Terms):** Required if `data_access != "none"`.
- **Check F (Onsite Staff Credentials):** Required if `onsite_service == true`.

## Procedure
1. Inspect **A** and **B** always.
2. Inspect **C**, **D**, **E**, and **F** based on their conditions.
3. Resolve conflicts by inspecting all checks and including findings.
4. Submit the report with applicable checks and findings.
```