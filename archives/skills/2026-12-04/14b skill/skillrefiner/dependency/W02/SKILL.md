---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Direct Target Execution** (Cluster 0/1): When the target output is not present in available_outputs, directly execute the processing tool that produces it (e.g., treat_core for output:treat_core) **only after verifying** via inspect that all required inputs for that tool are satisfied. Avoid unrelated operations unless acceptance rules explicitly require them.

2. **Critical Sequence Compliance** (Cluster 2/3): For product-nova qualification, strictly follow the sequence:  
   `form_core → treat_core → (activate_joint/shape_joint) → calibrate_bench → assemble_unit → (tune_unit/package_unit if applicable)`  
   Each step requires explicit inspection to confirm prior outputs are present in available_outputs.

3. **Prerequisite Verification** (Cluster 102/101/103): Before executing **any** operation:  
   - Use inspect to verify all required inputs for the tool are present in available_outputs or starting_stock.  
   - Specifically, **output:calibrate_bench must be present** before executing assemble_unit.  
   - Skip operations with unmet prerequisites and report missing dependencies explicitly.

4. **Submission Guardrails** (Cluster 3/100):  
   - Use finish_work_order **only after** inspect confirms all required outputs for the target are present in available_outputs.  
   - Never execute deliver or assemble_unit without first verifying all prerequisites via inspect.

**Failure Prevention:**  
- Assume no operation can proceed without explicit input verification (Cluster 102/101).  
- Treat all acceptance rules as hard constraints, not suggestions (Cluster 103).