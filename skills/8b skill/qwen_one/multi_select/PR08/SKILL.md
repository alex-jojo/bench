

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Applicable Always**  
   - *Condition*: Always required, regardless of attributes.  
   - *Evidence*: Applied in all trajectories (R01–R20).  

2. **Check B (Account Ownership)**  
   - **Applicable Always**  
   - *Condition*: Always required, regardless of attributes.  
   - *Evidence*: Applied in all trajectories (R01–R20).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if** `settlement_channel == "direct"`  
   - *Condition*: Triggered when payments are settled directly.  
   - *Evidence*: Applied in R01, R03, R08, R19 (direct channel).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel == "platform"`  
   - *Condition*: Triggered when payments are settled via a platform.  
   - *Evidence*: Applied in R02, R04, R05, R06, R09–R20 (platform channel).  

5. **Check E (Data Processing Terms)**  
   - **Applicable Always**  
   - *Condition*: Always required, regardless of attributes.  
   - *Evidence*: Applied in all trajectories (R01–R20).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service == true`  
   - *Condition*: Triggered when onsite staff are required.  
   - *Evidence*: Applied in R05, R08, R10, R13, R16, R18, R19 (onsite service true).  

---

#### **Procedure for Applying the Rules**
1. **Determine Applicable Checks**  
   - Use the rules above to select checks based on the application's attributes.  
   - For example:  
     - If `settlement_channel == "direct"`, include **Check C**.  
     - If `settlement_channel == "platform"`, include **Check D**.  
     - If `onsite_service == true`, include **Check F**.  
     - Always include **Checks A, B, and E**.  

2. **Inspect and Collect Evidence**  
   - Perform `inspect(application_id, check_id)` for each applicable check.  
   - Record findings and evidence IDs from the inspection results.  

3. **Submit Report**  
   - Use `submit_report(application_id, report)` with:  
     - A list of applicable checks, their findings, and evidence IDs.  
     - Decision:  
       - `approve` if all findings are valid (no defects).  
       - `request_changes` if any finding is defective (e.g., invalid material).  

---

#### **Unresolved Cases**
- **Check A and B**: No counterexamples found to contradict their universal applicability.  
- **Check C and D**: Mutually exclusive based on `settlement_channel`, no overlaps.  
- **Check F**: No evidence of dependency on `supplier_tier` or other attributes.  

This skill ensures consistent, rule-based application of checks across all supplier applications.