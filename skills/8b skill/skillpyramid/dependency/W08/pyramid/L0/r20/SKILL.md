---
name: dependency-w08-r20
description: |
  Provisional Skill: **Avoid Reprocessing Existing Outputs**
---

### Provisional Skill: **Avoid Reprocessing Existing Outputs**

#### **Supported Rules**  
1. **Direct Submission Rule**: If the required output (e.g., `output:treat_core`) is already present in the starting stock, submission via `finish_work_order` is valid and avoids unnecessary processing steps.  
2. **Single-Use Processing**: Attempting to reprocess an output already in the starting stock (e.g., `treat_core`) triggers a `candidate_void` failure, scrapping the workpiece. This applies to all tools where outputs are pre-supplied.  

#### **Applicability**  
- **Triggers**: When `inspect` confirms the target output exists in `available_outputs` at the start (e.g., `output:treat_core` in `starting_stock`).  
- **Excludes**: Cases where the target output is not pre-supplied (e.g., `form_core` requires explicit processing).  

#### **Unresolved Cases**  
- **Ambiguity in Tool Dependencies**: If a tool’s output is both pre-supplied and required for downstream steps (e.g., `calibrate_bench`), the order of operations may need reordering.  
- **Edge Case**: If a tool’s output is pre-supplied but not explicitly listed in `starting_stock` (e.g., a hidden or unobserved output), the rule may not apply.  

#### **Evidence Summary**  
- **Observed Failure**: Step 4 (`treat_core`) failed due to reprocessing an already existing output, confirming the rule.  
- **Valid Alternative**: Direct submission via `finish_work_order` (step 1) would have succeeded if applied.  

#### **Caveats**  
- This rule applies only to outputs explicitly listed in `starting_stock`.  
- Does not override dependencies where pre-supplied outputs are required as inputs for other tools.  

---  
This skill prioritizes inspecting `available_outputs` before processing and avoids redundant steps, ensuring efficiency and compliance with single-use processing constraints.
