

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Each check's applicability is determined by **at most two** of the five public attributes:  
- **settlement_region** (domestic/overseas)  
- **settlement_channel** (direct/platform)  
- **data_access** (none/anonymous/personal)  
- **onsite_service** (true/false)  
- **supplier_tier** (standard/premium)  

---

### **Check Applicability Rules**
1. **Check A (Entity identity):**  
   - **Always applicable** (rewarded in all trajectories where inspected).  
   - **Rule:** Always required.  

2. **Check B (Account ownership):**  
   - **Always applicable** (rewarded in all trajectories where inspected).  
   - **Rule:** Always required.  

3. **Check C (Direct settlement documents):**  
   - **Applicable when** `settlement_channel == "direct"` **and** `data_access == "none"`.  
   - **Counterexample:** Trajectory **R04** (settlement_channel: direct, data_access: personal) had reward 1, suggesting a potential exception.  
   - **Rule:** Required if `settlement_channel == "direct"` and `data_access == "none"`.  

4. **Check D (Platform payment authorization):**  
   - **Applicable when** `settlement_channel == "platform"` **or** `data_access == "anonymous"`.  
   - **Counterexample:** Trajectory **R08** (settlement_channel: direct, data_access: anonymous) had reward 1, suggesting a potential exception.  
   - **Rule:** Required if `settlement_channel == "platform"` or `data_access == "anonymous"`.  

5. **Check E (Data processing terms):**  
   - **Applicable when** `data_access != "none"` (i.e., `data_access == "anonymous"` or `data_access == "personal"`).  
   - **Rule:** Required if `data_access` is not "none".  

6. **Check F (Onsite staff credentials):**  
   - **Always applicable** (rewarded in all trajectories where inspected).  
   - **Rule:** Always required.  

---

### **Procedure for Applying the Rules**
1. **Determine the application's attributes** from the profile:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the rules:  
   - **Always inspect A, B, F**.  
   - **Inspect C if** `settlement_channel == "direct"` and `data_access == "none"`.  
   - **Inspect D if** `settlement_channel == "platform"` or `data_access == "anonymous"`.  
   - **Inspect E if** `data_access != "none"`.  

3. **Perform inspections** in any order, ensuring each check is inspected exactly once.  
4. **Submit the report** with findings and evidence IDs for all applicable checks.  
5. **Decision:**  
   - **Approve** if all applicable checks pass (no defective findings).  
   - **Request changes** if any check has a defective finding (e.g., `check E` missing terms).  

---

### **Unresolved Cases**
- **Check C** and **Check D** have ambiguous rules due to conflicting trajectories (e.g., `settlement_channel == "direct"` with `data_access != "none"` still triggered Check C/D in some cases).  
- **Check F** was occasionally skipped in trajectories (e.g., R01, R03), but always rewarded when inspected.  

---

### **Example Skill Implementation**
```markdown
**Skill: Supplier Application Review Rules**
- Always inspect checks A, B, and F.
- Inspect check C if settlement_channel is "direct" and data_access is "none".
- Inspect check D if settlement_channel is "platform" or data_access is "anonymous".
- Inspect check E if data_access is not "none".
- Submit findings for all applicable checks, and approve if no defective findings are found.
```

This skill ensures systematic review of supplier applications based on fixed rules derived from historical trajectories.