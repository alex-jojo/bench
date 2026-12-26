---
name: dependency-w11-r20
description: |
  Provisional Skill: **Avoid Redundant Processing on Pre-Existing Outputs**
---

### Provisional Skill: **Avoid Redundant Processing on Pre-Existing Outputs**

#### **Supported Rules**  
1. **Pre-Existence Check**: If a required output (e.g., `output:treat_core`) is already present in the starting stock, the corresponding processing tool (e.g., `treat_core`) should not be applied.  
   - **Applicability**: Valid for outputs explicitly listed in `starting_stock`.  
   - **Observation**: In this case, `output:treat_core` was already in the starting stock, but the tool was executed, leading to a failure.  

2. **Dependency Relevance**: Processing steps are only required if their outputs are not already satisfied by the starting stock or prior operations.  
   - **Applicability**: Applies to all tools where the output is a terminal deliverable (e.g., `treat_core`).  
   - **Observation**: The `form_core` step was valid (output added), but `treat_core` was redundant and caused a conflict.  

#### **Unresolved Cases**  
- **Alternative Explanation**: Could the `treat_core` tool require additional inputs (e.g., a calibrated fixture or tuned unit) not accounted for in the starting stock? The trajectory does not specify such dependencies, leaving this possibility open.  

#### **Evidence Rules Out**  
- **Redundant Execution**: Applying a tool whose output is already present in the starting stock permanently scraps the workpiece (as seen in step 4).  

#### **Preserved Alternatives**  
- **Untested Possibility**: If `treat_core` is designed to modify or verify an existing output (e.g., quality checks), it might still be necessary in other contexts. However, this instance demonstrates that such processing is unnecessary when the output is already fulfilled.  

#### **Actionable Guidance**  
- **Inspect First**: Use `inspect` to confirm whether a required output exists in `available_outputs` before invoking its corresponding tool.  
- **Avoid Reprocessing**: If the output is already present, prioritize submission (`finish_work_order`) to prevent irreversible failures.  

This skill ensures minimal calls and avoids errors from redundant operations.
