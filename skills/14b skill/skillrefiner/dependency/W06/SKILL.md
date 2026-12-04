---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience, with explicit prerequisite validation.

## Workflow dependency skill

### Learning objective
Infer reusable processing and acceptance rules from work-order histories while enforcing mandatory prerequisite checks to avoid irreversible failures.

### Reinforced Rules
1. **Direct Execution with Verification** (Cluster 2/1): When a tool's output matches the target requirement, first inspect available_outputs to confirm the output is missing. Execute the tool directly only if prerequisites are satisfied or not explicitly required by acceptance rules.

2. **Minimal Processing Path** (Cluster 1): If the target output can be produced directly by a single processing tool with available inputs, execute that tool immediately without intermediate steps.

3. **Strict Sequential Dependencies** (Cluster 3/0): 
   - To produce `assemble_unit`, `treat_core` → `form_core` → `shape_joint` must be completed in sequence.
   - `calibrate_bench` must precede `assemble_unit`.
   - `tune_unit` must precede `package_unit`.
   - `package_unit` must precede `deliver`.

4. **Mandatory Prerequisite Checks** (Cluster 100/101/102):
   - Before executing any processing tool, explicitly verify all required inputs are present in available_outputs using the inspect tool. If not, defer execution.
   - Before executing `assemble_unit` or `tune_unit`, inspect and confirm all required inputs are present.
   - Before submitting via `deliver`, explicitly verify `package_unit` is complete, which requires prior completion of `tune_unit`.

5. **Starting Stock Utilization** (Cluster 1/0): Skip steps whose outputs are already present in starting_stock, but validate via inspect before assuming availability.