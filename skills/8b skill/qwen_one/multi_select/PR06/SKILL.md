

### Reusable Skill for Supplier Application Review

#### **Check A: Entity Identity**  
**Applicability Rule**: Always applicable.  
**Evidence**: Inspected in all trajectories (R01-R20) regardless of attributes.  
**Unresolved**: No counterexamples found; always required.

#### **Check B: Account Ownership**  
**Applicability Rule**: Always applicable.  
**Evidence**: Inspected in all trajectories (R01-R20) regardless of attributes.  
**Unresolved**: No counterexamples found; always required.

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Applicable if `settlement_channel == "direct"`.  
**Evidence**:  
- R01 (direct): reward 1.  
- R02 (platform): reward 0.  
- R04 (direct): reward 1.  
- R05 (direct): reward 1.  
- R06 (direct): reward 1.  
- R08 (direct): reward 1.  
- R09 (direct): reward 1.  
- R10 (direct): reward 1.  
- R13 (direct): reward 1.  
- R14 (direct): reward 1.  
- R17 (direct): reward 1.  
- R18 (direct): reward 1.  
- R20 (direct): reward 1.  
**Unresolved**: No contradictions; rule consistent.

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Applicable if `settlement_channel == "platform"`.  
**Evidence**:  
- R02 (platform): reward 1.  
- R03 (platform): reward 1.  
- R07 (platform): reward 1.  
- R11 (platform): reward 1.  
- R12 (platform): reward 1.  
- R13 (direct): reward 0.  
- R17 (direct): reward 0.  
- R18 (direct): reward 0.  
**Unresolved**: No contradictions; rule consistent.

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Applicable if `data_access != "none"` **and** `onsite_service == true`.  
**Evidence**:  
- R04 (personal, false): reward 1 (contradiction).  
- R05 (anonymous, false): reward 0.  
- R06 (personal, false): reward 1 (contradiction).  
- R09 (personal, false): reward 1 (contradiction).  
- R11 (personal, true): reward 1.  
- R13 (anonymous, true): reward 1.  
- R19 (anonymous, false): reward 0.  
**Unresolved**: Contradictions exist (e.g., R04, R06, R09). May depend on additional attributes or unresolved conditions.

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Applicable if `onsite_service == true`.  
**Evidence**:  
- R01 (true): reward 1.  
- R02 (true): reward 1.  
- R03 (false): reward 0.  
- R04 (false): reward 0.  
- R05 (true): reward 1.  
- R06 (true): reward 1.  
- R07 (true): reward 1.  
- R08 (false): reward 0.  
- R09 (true): reward 1.  
- R10 (false): reward 0.  
- R11 (true): reward 1.  
- R13 (true): reward 1.  
- R14 (false): reward 0.  
- R15 (true): reward 0 (contradiction).  
- R16 (true): reward 1.  
- R17 (true): reward 1.  
- R18 (false): reward 0.  
- R19 (false): reward 0.  
- R20 (true): reward 0 (contradiction).  
**Unresolved**: Contradictions in R15 (true, reward 0) and R20 (true, reward 0). May depend on other attributes or unresolved conditions.

---

### **Procedure for Applying the Rules**  
1. **Check Applicability**:  
   - **Check C**: If `settlement_channel == "direct"`, inspect.  
   - **Check D**: If `settlement_channel == "platform"`, inspect.  
   - **Check F**: If `onsite_service == true`, inspect.  
   - **Check E**: If `data_access != "none"` **and** `onsite_service == true`, inspect (unresolved).  
   - **Check A and B**: Always inspect.  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - If any defective finding exists, request changes; otherwise, approve.  

3. **Handle Unresolved Cases**:  
   - For **Check E** and **Check F**, resolve contradictions by checking additional attributes (e.g., `supplier_tier`) or revisiting material validity.  

**Cite Trajectories**:  
- **Check C**: R01, R02, R04, R05, R06, R08, R09, R10, R13, R14, R17, R18, R20.  
- **Check D**: R02, R03, R07, R11, R12, R13, R17, R18.  
- **Check E**: R02, R04, R05, R06, R09, R11, R13, R19.  
- **Check F**: R01, R02, R03, R05, R06, R07, R08, R09, R11, R13, R15, R16, R17, R18, R19, R20.  

**Final Decision**:  
Use the above rules to determine applicable checks, inspect, and submit findings. Unresolved cases (Check E and F) require further analysis or material validation.