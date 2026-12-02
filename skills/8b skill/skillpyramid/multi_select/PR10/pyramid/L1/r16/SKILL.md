---
name: multi-select-pr10-r16
description: |
  Supplier Application Check Applicability Rules with Reused Check C
---

### Provisional Skill: Supplier Application Check Applicability Rules with Reused Check C

#### **Supported Rules**
1. **Check C (Direct settlement documents)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: direct settlement document verification]  
   - **Applicability**: Required **only if** `settlement_channel == "direct"`.  
   - **Evidence**: In trajectory R16, `settlement_channel` was "platform" (reward 0 for check C), ruling out applicability.  
   - **Unresolved**: No data for `settlement_channel == "direct"` to confirm if check C is always required in such cases.

2. **Check D (Platform payment authorization)**  
   - **Applicability**: Required **if** `settlement_channel == "platform"`.  
   - **Evidence**: In trajectory R16, `settlement_channel` was "platform" (reward 1 for check D).  
   - **Unresolved**: No data to confirm if other attributes (e.g., `settlement_region`) could override this rule.

3. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required **only if** `onsite_service == true`.  
   - **Evidence**: In trajectory R16, `onsite_service` was false (reward 0 for check F), ruling out applicability.  
   - **Unresolved**: No data for `onsite_service == "true"` to confirm if check F is always required in such cases.

4. **Check E (Data processing terms)**  
   - **Applicability**: Uncertain.  
   - **Evidence**: In trajectory R16, `data_access` was "anonymous" (reward 0 for check E). No data to determine if `data_access == "personal"` would trigger applicability.  
   - **Unresolved**: Requires further testing to establish conditions.

5. **Check A (Entity identity)**  
   - **Applicability**: Always required?  
   - **Evidence**: In trajectory R16, check A was applicable (reward 1), but no data to confirm if this holds across all applications.  
   - **Unresolved**: A single example cannot establish an "always" rule.

6. **Check B (Account ownership)**  
   - **Applicability**: Always required?  
   - **Evidence**: In trajectory R16, check B was applicable (reward 1), but no data to confirm if this holds across all applications.  
   - **Unresolved**: A single example cannot establish an "always" rule.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `settlement_channel` to determine checks C (direct) and D (platform).  
   - Use `onsite_service` to determine check F.  
   - Use `data_access` (if "personal") to determine check E.  
   - Assume checks A and B are always required (untested but observed in R16).  

2. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs from the current episode.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**
- **Check E**: No data to determine conditions for applicability.  
- **Checks A and B**: No evidence to confirm if they are always required.  
- **Checks C, D, F**: Rules are tentative and require validation on additional trajectories.  

---

#### **Citations**
- **Trajectory R16**:  
  - Check C: Step 1 (reward 0).  
  - Check D: Step 3 (reward 1).  
  - Check F: Step 6 (reward 0).  
  - Check E: Step 4 (reward 0).  
  - Checks A and B: Steps 2 and 5 (reward 1).
