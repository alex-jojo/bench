workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Prerequisite Verification**: Execute `inspect` before any processing step to confirm all dependencies are met (from Cluster 102). 
2. **Direct Execution**: If a tool's output matches the target and prerequisites are confirmed via `inspect`, execute it directly (from Cluster 2). 
3. **Dependency Chain**: `form_core` → `shape_joint` → `assemble_unit` → `tune_unit` → `deliver` (from Cluster 1 & 3). 
4. **Treat Core Rule**: If `output:treat_core` is in starting_stock, `form_core` is required before submission (from Cluster 0). 
5. **Calibration Requirement**: `calibrate_bench` is mandatory before `assemble_unit` and `tune_unit` (from Cluster 3). 
6. **Submission Tool**: Use `finish_work_order` for local targets, `deliver` for product delivery (from Cluster 3). 

### Guardrails
- Never assume prerequisites are met; always verify via `inspect`.
- `form_core` is required even if `treat_core` is available.
- `assemble_unit` requires both `form_core` and `calibrate_bench`.
- `tune_unit` requires `shape_joint`, `assemble_unit`, and `calibrate_bench` in sequence.