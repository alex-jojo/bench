

# Skill: Comprehensive Workflow for Deliverable Generation

## Application Procedure
1. **Initial Inspection**: Use `inspect` to confirm available outputs (`starting_stock`) and missing prerequisites.  
2. **Determine Target Output**: Identify the required deliverable (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`).  
3. **Execute Conditional Steps**: Follow the conditional rules to select tools based on the target output and current state.  
4. **Publish**: Once the deliverable is met, use `publish` to finalize the worksheet.  

---

## Conditional Rules

### **Rule 1: Direct Store Expansion**  
- **If**: Required output is `store_expanded` and `store_expanded` is not present.  
- **Then**: Apply `expand_store` first.  
- **Why**: R01 confirms `expand_store` alone suffices for `store_expanded` without needing other expansions.  
- **Exception**: If `store_expanded` is already present (e.g., from supplier), skip this step.  

---

### **Rule 2: Period Expansion**  
- **If**: Required output is `period_expanded`.  
- **Then**: Apply `expand_period` first.  
- **Why**: R02 and R11 confirm `expand_period` produces `period_expanded` directly.  
- **Exception**: If `period_expanded` is already present, skip this step.  

---

### **Rule 3: Account Expansion**  
- **If**: Required output is `account_expanded` and `account_expanded` is missing.  
- **Then**: Apply `expand_account` first.  
- **Why**: R03 and R13 confirm `expand_account` generates `account_expanded` directly.  
- **Exception**: If `account_expanded` is already present, skip this step.  
- **Dependency**: Requires `dictionary_attached` (R13) to avoid voiding the candidate.  

---

### **Rule 4: Dictionary Attachment**  
- **If**: Required output is `dictionary_attached` and `dictionary_attached` is missing.  
- **Then**: Apply `load_dictionary` first.  
- **Why**: R04, R05, R06, R12, and R16 confirm `load_dictionary` is necessary for mapping and other dependent steps.  
- **Exception**: If `dictionary_attached` is already present, skip this step.  
- **Dependency**: Requires `account_index` (R12) to avoid voiding the candidate.  

---

### **Rule 5: Mapping Lines**  
- **If**: Required output is `mapped_rows`.  
- **Then**: Apply `load_dictionary`, `expand_account`, and `map_lines` in sequence.  
- **Why**: R05, R06, R10, and R16 confirm this sequence ensures prerequisites (`dictionary_attached`, `account_expanded`) are met.  
- **Exception**: If `mapped_rows` is already present, skip this step.  

---

### **Rule 6: Aggregation for Totals**  
- **If**: Required output is `store_totals`.  
- **Then**: Apply `load_dictionary`, `map_lines`, `aggregate`, and `publish` in sequence.  
- **Why**: R07 and R17 confirm `map_lines` must precede `aggregate` to produce valid totals.  
- **Exception**: If `store_totals` is already present, skip this step.  

---

### **Rule 7: Source Rows via Account Expansion**  
- **If**: Required output is `source_rows` and `source_rows` is missing.  
- **Then**: Apply `expand_account` first.  
- **Why**: R08 and R20 suggest `expand_account` indirectly generates `source_rows` when `account_index` and `dictionary_attached` are present.  
- **Exception**: If `source_rows` is already present, skip this step.  

---

### **Rule 8: Avoid Reapplying Index Accounts**  
- **If**: `account_index` is already present in `starting_stock` or `available_outputs`.  
- **Then**: Skip `index_accounts`.  
- **Why**: R14 confirms reapplying `index_accounts` voids the candidate.  
- **Exception**: If `account_index` is missing, apply `index_accounts` after `expand_account`.  

---

### **Rule 9: Validate Prerequisites Before Publishing**  
- **If**: `publish` is called and required outputs (e.g., `dictionary_attached`, `mapped_rows`, `store_totals`) are missing.  
- **Then**: Revert to previous steps to fulfill prerequisites.  
- **Why**: R19 and R18 confirm publication fails without all required outputs.  

---

## Unresolved Cases

1. **Tool Dependency Conflicts**:  
   - **Case**: If `expand_period` is called without `source_rows` or `store_expanded`, does it fail? (R11 suggests failure, but root cause is unclear.)  
   - **Uncertainty**: Whether `expand_period` requires additional prerequisites beyond `dictionary_attached`.  

2. **Generalization of Rules**:  
   - **Case**: Does `expand_account` always generate `source_rows` when `account_index` and `dictionary_attached` are present? (R08 and R20 suggest this, but not universally tested.)  
   - **Uncertainty**: Whether this applies to all configurations (e.g., different data formats).  

3. **Alternative Tool Orders**:  
   - **Case**: Could `expand_store` or `expand_period` be applied before `expand_account` for `mapped_rows`? (R10 and R05 suggest no, but untested.)  
   - **Uncertainty**: Whether reordering expansions affects mapping success.  

4. **Voiding Candidates**:  
   - **Case**: If `map_lines` is applied without `source_rows`, does it always void the candidate? (R15 confirms this, but untested for other scenarios.)  
   - **Uncertainty**: Whether other tools (e.g., `aggregate`) could bypass this dependency.  

---

## Notes  
- **Optimality**: Prioritize minimal steps (e.g., `expand_store` for `store_expanded`) to reduce calls.  
- **Dependencies**: Always check for prerequisites (e.g., `dictionary_attached` for `map_lines`) via `inspect`.  
- **Exceptions**: If a step fails, revert to earlier steps to fulfill missing outputs.  

This skill synthesizes all 20 sources into a structured, executable guide while preserving edge cases and unresolved dependencies.