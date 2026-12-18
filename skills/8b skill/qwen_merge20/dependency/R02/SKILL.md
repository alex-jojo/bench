

# Markdown Skill: Data Processing Workflow for Deliverables

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify `starting_stock` and `available_outputs`.  
2. **Check Required Output**: Determine the target deliverable (e.g., `store_expanded`, `mapped_rows`, `store_totals`).  
3. **Follow Conditional Rules**: Execute steps based on the deliverable and prerequisites.  
4. **Publish When Ready**: Use `publish` only when the deliverable is fully achieved.  

---

## Conditional Rules

### 1. **Direct Expansion for Simple Deliverables**
- **If** the required output is `period_expanded`, `store_expanded`, or `account_expanded`:  
  - **Do**: Apply `expand_period`, `expand_store`, or `expand_account` directly.  
  - **Why**: These outputs are standalone and do not require intermediate steps (validated by R01, R02, R03).  
  - **Exception**: If the deliverable requires nested groupings (e.g., `store_totals`), expand sequentially (see Rule 3).  

### 2. **Dictionary Attachment as Prerequisite**
- **If** `dictionary_attached` is required:  
  - **Do**: Call `load_dictionary` **before** `index_accounts` or `map_lines` (validated by R04, R12).  
  - **Exception**: If `dictionary_attached` is already in `starting_stock`, skip this step.  

### 3. **Sequential Expansion for Nested Groupings**
- **If** the deliverable requires `account_expanded` or `store_totals`:  
  - **Do**: Expand groups in this order:  
    1. `expand_period` → 2. `expand_store` → 3. `expand_account` (validated by R03, R08).  
  - **Why**: This aligns with the "outermost remaining group" constraint.  
  - **Exception**: Skip expansions if outputs are already present in `starting_stock`.  

### 4. **Mapping Lines Requires Prerequisites**
- **If** `mapped_rows` is the target:  
  - **Do**: Execute `index_accounts` → `expand_account` → `map_lines` (validated by R05, R06, R10).  
  - **Exception**: If `source_rows` is already available (e.g., via `expand_account`), skip `index_accounts`.  

### 5. **Aggregation After Mapping**
- **If** `store_totals` is the target:  
  - **Do**: After `mapped_rows`, apply `aggregate` (validated by R07, R10).  
  - **Exception**: Skip if the deliverable requires raw data (e.g., `mapped_rows`).  

### 6. **Avoid Redundant Operations**
- **If** an output (e.g., `dictionary_attached`) is already in `available_outputs`:  
  - **Do**: Skip reprocessing (validated by R14).  
  - **Exception**: If the output is voided by prior actions, reapply the tool.  

### 7. **Publish Only When Deliverable is Met**
- **If** the deliverable is met (e.g., `store_expanded`, `mapped_rows`, `store_totals`):  
  - **Do**: Call `publish`.  
  - **Exception**: If prerequisites are missing (e.g., `source_rows` not available), do not publish (validated by R15, R16).  

---

## Unresolved Cases

### 1. **Order of Expansions**
- **Uncertainty**: Does the sequence `period → store → account` apply universally, or could alternative orders (e.g., `store → period → account`) work?  
- **Evidence**: R03 and R08 validate the stated order, but other sequences remain untested.  

### 2. **Dictionary Dependency**
- **Uncertainty**: Is `load_dictionary` strictly required for all `index_accounts` workflows, or are there exceptions?  
- **Evidence**: R12 confirms failure without `load_dictionary`, but R04 shows it can be skipped if `dictionary_attached` is preloaded.  

### 3. **Source Rows Generation**
- **Uncertainty**: Is `source_rows` a base input or derived from other steps (e.g., `expand_account`)?  
- **Evidence**: R15 and R16 show `source_rows` is required for `map_lines`, but its generation mechanism is untested.  

### 4. **Aggregate vs. Map Lines**
- **Uncertainty**: Can `aggregate` be applied without `mapped_rows` in some contexts?  
- **Evidence**: R17 confirms failure when `map_lines` is skipped, but no evidence rules out alternative paths.  

---

## Notes
- **Generalization**: Rules are context-specific to the observed trajectories (R01–R20).  
- **Work Unit Constraints**: If work units are limited, prioritize critical steps (e.g., `load_dictionary`, `map_lines`) over non-essential ones (e.g., `inspect`).  
- **Irreversible Failures**: Avoid actions that void the candidate (e.g., redundant expansions, missing prerequisites).  

This skill synthesizes 20 source rules into a structured, executable workflow while preserving edge cases and unresolved dependencies.