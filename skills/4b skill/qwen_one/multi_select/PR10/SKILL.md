

### Reusable Skill: Supplier Application Review Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Condition**: Always applicable regardless of attributes.  
   - **Observation**: Performed in all trajectories, finding consistent or mismatch based on applicant vs. credential name.

2. **Check B (Account Ownership)**  
   - **Always Required**  
   - **Condition**: Always applicable regardless of attributes.  
   - **Observation**: Performed in all trajectories, finding consistent or mismatch based on entity ID alignment.

3. **Check C (Direct Settlement Documents)**  
   - **Required when** `settlement_channel = "direct"`  
   - **Condition**: Required if the payment channel is direct.  
   - **Observation**: Performed in trajectories with `settlement_channel = "direct"` (e.g., R02, R03, R05), but not always (e.g., R01, R04, R11).  

4. **Check D (Platform Payment Authorization)**  
   - **Required when** `settlement_channel = "platform"`  
   - **Condition**: Required if the payment channel is platform.  
   - **Observation**: Performed in trajectories with `settlement_channel = "platform"` (e.g., R05, R08, R12), but not always (e.g., R02, R01, R04).  

5. **Check E (Data Processing Terms)**  
   - **Always Required**  
   - **Condition**: Always applicable regardless of attributes.  
   - **Observation**: Performed in all trajectories, finding consistent or missing terms based on data access and terms presence.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required when** `onsite_service = true`  
   - **Condition**: Required if onsite service is true.  
   - **Observation**: Performed in trajectories with `onsite_service = true` (e.g., R03, R05, R06, R07, R13), but not always (e.g., R01, R02, R04, R11).  

---

#### **Procedure for Applying Rules**
1. **Inspect All Applicable Checks**:  
   - Apply checks based on the above conditions. For example:  
     - If `settlement_channel = "direct"`, inspect **C**.  
     - If `settlement_channel = "platform"`, inspect **D**.  
     - If `onsite_service = true`, inspect **F**.  
     - Always inspect **A**, **B**, and **E**.  

2. **Submit Report**:  
   - Include **all applicable checks** with their findings and evidence IDs.  
   - Use **`request_changes`** if any check fails (e.g., mismatch, invalid material).  
   - Use **`approve`** if all checks pass.  

3. **Handle Unresolved Cases**:  
   - If a check is not inspected in a trajectory (e.g., **C** in R01), preserve the rule and reinspect if necessary.  
   - For **E**, ensure terms are present (e.g., `purpose_limitation`, `access_control`, `deletion`).  

---

#### **Example: Trajectory R01 (settlement_channel = "direct", onsite_service = false)**  
- **Applicable Checks**: A, B, E  
- **Findings**:  
  - **A**: Consistent (S1 vs S1).  
  - **B**: Consistent (U1 vs U1).  
  - **E**: Data terms missing (terms_present = ["purpose_limitation", "access_control"]).  
- **Decision**: `request_changes` (due to missing terms in E).  

---

#### **Key Unresolved Cases**  
- **Check C**: Not always inspected when `settlement_channel = "direct"` (e.g., R01).  
- **Check D**: Not always inspected when `settlement_channel = "platform"` (e.g., R02).  
- **Check F**: Not always inspected when `onsite_service = true` (e.g., R03, R05).  

**Note**: These exceptions may stem from incomplete inspections in trajectories, but the rules are based on the observed patterns across all trajectories.  

--- 

**Skill Output**:  
Use the above rules to determine applicable checks for each supplier application. Always inspect **A**, **B**, and **E**. Inspect **C** if `settlement_channel = "direct"`, **D** if `settlement_channel = "platform"`, and **F** if `onsite_service = true`. Submit a report with findings and decisions based on the checks.