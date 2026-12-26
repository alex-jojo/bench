

# Supplier Application Review Skill (PR02)

## Applicability Rules

### Confirmed Conditions
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: R08, R13, R14, R19, R20 (reward=1 for direct settlements; reward=0 for platform).  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: R08, R13, R19, R20 (reward=1 for platform; reward=0 for direct).  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: R04, R07, R14, R20 (reward=1 for personal data access; reward=0 for anonymous/none).  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: R01, R04, R07, R15, R20 (reward=1 for onsite_service=true; reward=0 for false).  

5. **Check A (Entity identity)**  
   - **Applies when**: **Always required** (no attribute dependency confirmed)  
   - **Evidence**: R08, R10, R12, R20 (reward=1 in all cases, but no attribute correlation).  

6. **Check B (Account ownership)**  
   - **Applies when**: **Always required** (no attribute dependency confirmed)  
   - **Evidence**: R08, R10, R12, R20 (reward=1 in all cases, but no attribute correlation).  

---

### Unresolved Cases
- **Check A/B**: No attribute dependency confirmed (could be always required or tied to unobserved factors like `supplier_tier`).  
- **Check C/D**: No evidence for applicability when `settlement_channel` is **overseas** or **other values**.  
- **Check E**: No evidence for applicability when `data_access == "anonymous"` or `none`.  
- **Check F**: No evidence for applicability when `onsite_service == false` or `supplier_tier == "standard"`.  

---

## Procedure

### Step 1: Identify Public Attributes
Extract the following from the application:  
- `settlement_region`  
- `settlement_channel`  
- `data_access`  
- `onsite_service`  
- `supplier_tier`  

### Step 2: Determine Applicable Checks
- **Always inspect**: **Check A** and **Check B** (no attribute dependency).  
- **Inspect if condition met**:  
  - **Check C**: If `settlement_channel == "direct"`.  
  - **Check D**: If `settlement_channel == "platform"`.  
  - **Check E**: If `data_access == "personal"`.  
  - **Check F**: If `onsite_service == true`.  

### Step 3: Inspect and Record
- Use `inspect(application_id, check_id)` for all applicable checks.  
- Record `finding` and `evidence_id` from each inspection.  

### Step 4: Submit Report
- Include **only applicable checks** in the report.  
- **Decision**:  
  - `approve` if all findings are **"consistent"**.  
  - `request_changes` if **any finding is defective** (e.g., `data_terms_missing`, `account_owner_mismatch`).  
- Reserve **1 call** for `submit_report`.  

---

## Unresolved Cases
- **Check A/B**: Cannot confirm if always required or conditional on unobserved attributes (e.g., `supplier_tier`).  
- **Check C/D**: No data on applicability for `settlement_channel == "overseas"` or other values.  
- **Check E/F**: No data on applicability for `data_access == "anonymous"/none` or `onsite_service == false`.  

---

## Notes
- **Single-example limitations**: Rules for A/B/C/D/E/F are based on **single or limited observations**.  
- **No always/never rules**: Avoid assuming universal applicability (e.g., Check A may depend on unobserved attributes).  
- **Material validity**: Does not affect applicability (e.g., defective credentials still require inspection).  

**Cited Trajectories**: R01–R20 (specific steps and rewards for each check).