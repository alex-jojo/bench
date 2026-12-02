---
name: dependency-w04-r06
description: |
  Provisional Skill: Direct Tool Activation with Core Preparation Prerequisite
---

### Provisional Skill: Direct Tool Activation with Core Preparation Prerequisite  
**Supported Rules**:  
1. **Core Preparation First**: Execute `core-preparation-sequence` to ensure `output:form_core` is available before activating direct tools.  
2. **Direct Processing**: If the target output is a direct product of a single tool (e.g., `output:calibrate_bench` from `calibrate_bench`), activate that tool immediately after core preparation.  
3. **Inspection Confirmation**: Post-processing inspection (`inspect`) verifies the output is available and confirms completed operations.  
4. **Submission**: Use `finish_work_order` to submit the target output once confirmed, as no further processing is required.  

**Applicability**:  
- Valid when the work order’s required output matches a tool’s sole product (e.g., `calibrate_bench` → `output:calibrate_bench`).  
- Requires core preparation sequence as a prerequisite for workflows involving joint or assembly operations.  

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- `core-preparation-sequence` must be completed to provide `output:form_core` as a prerequisite.  
- No pre-existing `output:treat_core` or `output:form_core`.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core preparation required | provides: treated and formed core]  
2. Execute `calibrate_bench` to produce `output:calibrate_bench`.  
3. Inspect to confirm `output:calibrate_bench` and completed operations.  
4. Submit via `finish_work_order` once verified.  

**Verification**  
- `inspect` confirms `output:form_core` (from core-preparation-sequence) and `output:calibrate_bench` are present in `available_outputs`.  
- `episode_completed_operations` lists `core-preparation-sequence`, `calibrate_bench`, and inspection as completed.  

**Constraints / Guardrails**  
- Core preparation sequence is mandatory for this workflow.  
- Cannot skip core preparation; it ensures prerequisite materials are available.  
- Reusing this sequence avoids redundant core processing in workflows requiring direct tool activation.  

**Output**  
- `output:calibrate_bench` as the final product of the sequence, ready for submission.
