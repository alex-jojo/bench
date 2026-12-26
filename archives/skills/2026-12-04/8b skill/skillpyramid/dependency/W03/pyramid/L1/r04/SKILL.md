---
name: dependency-w03-r04
description: |
  Product-Solis Acceptance via Joint Activation and Shaping with Direct Tool Execution
---

### Product-Solis Acceptance via Joint Activation and Shaping  

**Supported Rules:**  
1. **Core Requirements:**  
   - The product-solis target requires **`output:activate_joint`** (already in starting stock) and **`output:shape_joint`** (produced by executing the `shape_joint` tool directly).  
   - Submission via `finish_work_order` is valid when these two outputs are available.  

2. **Processing Dependencies:**  
   - **`shape_joint`** must be executed after `activate_joint` is confirmed (via inspection).  
   - No additional steps (e.g., `calibrate_bench`, `form_core`, `treat_core`) are required for this trajectory.  

**Applicability:**  
- Applicable when starting stock includes `output:activate_joint` and the product-solis acceptance rule requires only `output:activate_joint` and `output:shape_joint`.  
- Requires inspection to verify availability of outputs before submission.  

**Unresolved Cases:**  
- **Alternative Paths:** Other trajectories might require additional steps (e.g., `form_core`, `tune_unit`) if the product-solis acceptance rule includes more outputs.  
- **Untested Possibility:** Could `assemble_unit` or `package_unit` be part of a different valid workflow? The evidence does not rule this out, as this trajectory only demonstrates one valid path.  

**Observations:**  
- The terminal success confirms that `finish_work_order` accepts the workpiece when `output:activate_joint` and `output:shape_joint` are available.  
- Repeating `shape_joint` or omitting it would fail (e.g., `shape_joint` is irreversible and required for this case).  

**Caveats:**  
- This example does not establish universal rules; other workflows may involve different dependencies.  
- Inspection is critical to validate outputs before submission.

## Workflow
1. Confirm `output:activate_joint` is available from starting stock.  
2. [reuse skill: direct-tool-execution | when: shape_joint execution required | provides: shaped joint output]  
3. Inspect `available_outputs` to verify `output:shape_joint` is produced.  
4. Submit via `finish_work_order` when both `output:activate_joint` and `output:shape_joint` are confirmed.  

## Constraints / Guardrails
- `shape_joint` must be executed directly without prerequisites.  
- `output:activate_joint` must already be present in starting stock.  
- Inspection is mandatory before submission.  
- No intermediate steps (e.g., calibration, core treatment) are allowed in this trajectory.
