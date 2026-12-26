---
name: multi-select-pr03-r17
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

**Supported Rules**  
1. **Check D (Platform Payment Authorization)** is **applicable** if `settlement_channel` is **platform**.  
   - *Evidence*: Trajectory R17, Step 1: `settlement_channel` is "platform", reward 1 for Check D.  
   - *Rule*: `settlement_channel == "platform"` → Check D applies.  

2. **Check E (Data Processing Terms)** is **inapplicable** if `data_access` is **none**.  
   - *Evidence*: Trajectory R17, Step 2: `data_access` is "none", reward 0 for Check E.  
   - *Rule*: `data_access == "none"` → Check E does **not** apply.  

3. **Check C (Direct Settlement Documents)** is **inapplicable** if `settlement_channel` is **platform**.  
   - *Evidence*: Trajectory R17, Step 4: `settlement_channel` is "platform", reward 0 for Check C.  
   - *Rule*: `settlement_channel == "platform"` → Check C does **not** apply.  

4. **Check F (Onsite Staff Credentials)** is **applicable** if `onsite_service` is **true**.  
   - *Evidence*: Trajectory R17, Step 6: `onsite_service` is true, reward 1 for Check F.  
   - *Rule*: `onsite_service == true` → Check F applies.  

5. **Check A (Entity Identity)** is **always applicable** (no attribute dependency observed).  
   - *Evidence*: Trajectory R17, Step 3: Check A was inspected with reward 1, no attribute correlation noted.  
   - *Rule*: Check A applies **regardless** of attributes.  

6. **Check B (Account Ownership)** is **always applicable** (no attribute dependency observed).  
   - *Evidence*: Trajectory R17, Step 5: Check B was inspected with reward 1, no attribute correlation noted.  
   - *Rule*: Check B applies **regardless** of attributes.  

---

**Unresolved Cases**  
- **Check E**: Could be applicable under other `data_access` values (e.g., "personal" or "anonymous"), but no evidence is provided in this trajectory.  
- **Check C**: Could be applicable if `settlement_channel` is "direct," but this case only tests "platform."  

---

**Procedure for Applying Rules**  
1. **Determine applicability** for each check using the above rules.  
2. **Inspect** all applicable checks (e.g., Check D if `settlement_channel` is "platform").  
3. **Collect findings** and **evidence IDs** from successful inspections.  
4. **Submit a report** with applicable checks, findings, and a decision:  
   - Use `approve` if all applicable checks pass.  
   - Use `request_changes` if any applicable check has a defective finding.  
5. **Complete all applicable checks** regardless of defects.  

**Example for New Application**:  
If a new application has `settlement_channel: "platform"` and `onsite_service: true`, Check D and F are required. Check E is skipped (due to `data_access: "none"`).  

**Citations**  
- Trajectory R17, Steps 1–6 and 7.  
- Policy: Checks depend on at most two attributes, independent of IDs or order.
