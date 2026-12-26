

# Markdown Skill: Task Execution for Deliverable Generation

## Application Procedure
1. **Determine Deliverable**: Identify the target output from the worksheet (e.g., `store_expanded`, `mapped_rows`, `store_totals`, etc.).  
2. **Check Prerequisites**: Use `inspect` to confirm available outputs and required dependencies.  
3. **Execute Steps**: Follow the sequence of operations based on the deliverable, ensuring all prerequisites are met.  
4. **Publish**: Once the deliverable is complete, use `publish` to finalize the worksheet.  

---

## Conditional Rules

### **1. Direct Expansion for Single Group Output**
- **If** the deliverable is `store_expanded`, `period_expanded`, or `account_expanded`:  
  - Perform `expand_store`, `expand_period`, or `expand_account` respectively.  
  - **Publish** immediately (no intermediate steps required).  
  - **Evidence**: Trajectories R01, R02, R03 confirm direct expansion generates the required output.  

### **2. Indexing and Expansion for Account Index**
- **If** the deliverable is `account_index`:  
  - Ensure `load_dictionary` is executed **before** `index_accounts`.  
  - **Prerequisite**: `dictionary_attached` must be present (from starting_stock or via `load_dictionary`).  
  - **Evidence**: Trajectory R12 rules out `index_accounts` without `load_dictionary`.  

### **3. Mapped Rows Generation**
- **If** the deliverable is `mapped_rows`:  
  - **Sequence**:  
    1. `load_dictionary` (if not already attached).  
    2. `index_accounts` (requires `dictionary_attached`).  
    3. `expand_account` (to unlock `source_rows`).  
    4. `map_lines` (requires `source_rows` and `account_index`).  
    5. **Publish**.  
  - **Evidence**: Trajectory R06 validates this sequence.  

### **4. Store Totals via Aggregation**
- **If** the deliverable is `store_totals`:  
  - **Sequence**:  
    1. `index_accounts` (to generate `account_index`).  
    2. `map_lines` (to produce `mapped_rows`).  
    3. `aggregate` (requires `mapped_rows` and grouping keys).  
    4. **Publish**.  
  - **Evidence**: Trajectory R07 confirms this workflow.  

### **5. Dictionary Attachment**
- **If** the deliverable is `dictionary_attached`:  
  - Directly call `load_dictionary` (if not already present).  
  - **Publish** immediately.  
  - **Evidence**: Trajectory R09 demonstrates success without expansions.  

---

## Unresolved Cases

### **1. Order of Group Expansions**
- **Uncertainty**: Whether `expand_account` must precede `expand_period`/`expand_store` (e.g., in R18).  
- **Evidence**: Trajectory R18 fails without `account_expanded`, but does not test ordering.  

### **2. Redundant Expansions**
- **Uncertainty**: If multiple expansions (e.g., `store`, `period`) are required, their order or necessity is untested (R02, R08).  

### **3. Mapping Without Source Rows**
- **Uncertainty**: Whether `map_lines` can succeed without explicit `source_rows` (R15, R16).  
- **Evidence**: Trajectory R15 fails due to missing `source_rows`, but R16 suggests `source_rows` may be implicitly available.  

### **4. Aggregation Prerequisites**
- **Uncertainty**: If `aggregate` requires `store_expanded` or other grouping keys beyond `mapped_rows` (R17).  

---

## Exceptions and Notes

- **Irreversible Failures**:  
  - Calling `load_dictionary` after `dictionary_attached` is already present voids the candidate (R14).  
  - Missing `account_index` or `mapped_rows` causes `map_lines` or `aggregate` to fail (R16, R17).  

- **Prerequisite Dependencies**:  
  - `expand_account` requires `account_index` (R13).  
  - `index_accounts` requires `load_dictionary` (R12).  

- **Instance-Specific Constraints**:  
  - Trajectories R01–R03 confirm direct expansion for single-group outputs.  
  - R06–R07 validate the `load_dictionary → index_accounts → map_lines` sequence for `mapped_rows`.  

---

## Final Output Requirements
- **Publication**: Only occurs after all required deliverables are present in `available_outputs`.  
- **Work Unit Limits**: Failed steps (e.g., missing prerequisites) consume calls but do not alter the worksheet.  

--- 

This skill synthesizes all supported cases, prioritizes validated sequences, and highlights unresolved dependencies while adhering to the task rules.