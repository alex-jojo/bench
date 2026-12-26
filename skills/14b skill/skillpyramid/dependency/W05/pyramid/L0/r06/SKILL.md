---
name: dependency-w05-r06
description: |
  Provisional Skill: Product-Vela Assembly Workflow
---

### Provisional Skill: Product-Vela Assembly Workflow

**Established Rules from Observations**  
- **Required Outputs for `product-vela`**:  
  The successful submission via `finish_work_order` confirms that the following outputs are sufficient for acceptance:  
  - `output:form_core` (core-forming station)  
  - `output:treat_core` (core-treatment station, pre-existing in starting stock)  
  - `output:calibrate_bench` (fixture calibration)  

- **Processing Sequence**:  
  1. **Form Core** (`form_core`) must be executed first, as it generates `output:form_core` (required for product-vela).  
  2. **Calibrate Bench** (`calibrate_bench`) is required to produce `output:calibrate_bench`, which is part of the acceptance criteria.  
  3. **Submission** (`finish_work_order`) is valid once all required outputs are present, even if other tools (e.g., `assemble_unit`, `package_unit`) are unused.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - Whether `assemble_unit` or `tune_unit` are optional dependencies for `product-vela` (not required in this case but unproven).  
  - Whether `output:calibrate_bench` is strictly necessary or if alternative calibration methods exist.  

- **Ruled Out**:  
  - The need for `package_unit` or `deliver` in this specific workflow (submission via `finish_work_order` sufficed).  
  - The requirement to repeat operations (e.g., re-running `form_core` after `inspect`), as this would scrap the workpiece.  

**Alternative Explanations Preserved**  
- The acceptance rules for `product-vela` may vary depending on unobserved configuration parameters (e.g., variant-specific requirements).  
- The pre-existing `output:treat_core` in starting stock may not always be guaranteed, requiring explicit execution of `treat_core` in other cases.  

**Constraints**  
- **Single-Use Processing**: Repeating `form_core` or `calibrate_bench` would permanently scrap the workpiece.  
- **Resource Efficiency**: This trajectory used 4 calls (optimal minimum is 3), suggesting `inspect` may be optional if dependencies are inferred from starting_stock.  

This skill assumes the observed workflow is representative of the `product-vela` acceptance rule but does not generalize to other product types or untested variants.
