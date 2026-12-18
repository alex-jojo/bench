---
name: dependency-w11-r07
description: |
  Provisional Skill: **Product-Acceptance Workflow for Orions with Pre-Activated Joints**
---

### Provisional Skill: **Product-Acceptance Workflow for Orions with Pre-Activated Joints**

#### **Supported Rules**  
1. **Dependency Order**:  
   - If the `activated_joint` is present in starting_stock, proceed with `shape_joint` → `calibrate_bench` → `tune_unit` before submission.  
   - These three steps (shaping, calibration, tuning) are sufficient to meet the `product-orion` acceptance rule when combined with the pre-existing `activated_joint`.  

2. **Submission Rule**:  
   - Use `finish_work_order` for product acceptance when the workpiece includes `activated_joint`, `shape_joint`, `calibrate_bench`, and `tune_unit` outputs.  

#### **Observations**  
- The trajectory confirms that the sequence `shape_joint`, `calibrate_bench`, `tune_unit` (in that order) completes the required outputs for `product-orion` without needing `form_core`, `treat_core`, or `assemble_unit`.  
- The pre-existing `activated_joint` in starting_stock eliminates the need to re-activate it.  
- The terminal success validates that the combination of these four outputs (including the pre-activated joint) satisfies the product acceptance rule.  

#### **Unresolved Cases**  
- **Alternative Paths**:  
  - The evidence does not rule out scenarios where `form_core` or `treat_core` might be required in other configurations (e.g., if the core is a mandatory component).  
  - The order of `calibrate_bench` and `tune_unit` was followed here, but other valid sequences (if allowed by rules) could exist.  
- **Generalization**:  
  - This workflow assumes the presence of `activated_joint` in starting_stock. If absent, `activate_joint` would be required, but this case does not test that scenario.  

#### **Key Constraints**  
- **No Overlap**: Repeating steps (e.g., re-calibrating after tuning) would fail due to irreversible processing rules.  
- **Resource Limits**: The trajectory used 3 work units (4 steps × 1 unit each), leaving 21 units, indicating no resource exhaustion in this case.  

This skill is applicable only to work orders with `activated_joint` in starting_stock and a target of `product-orion`. Other configurations may require additional steps or tools.
