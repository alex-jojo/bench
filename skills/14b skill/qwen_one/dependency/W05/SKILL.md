

### Reusable Skill: Processing Dependencies and Submission Logic

#### **Rules and Applicability**
1. **Inspect First**  
   - Always start with `inspect` to confirm available outputs and prerequisites. This avoids redundant steps and ensures compliance with processing dependencies (e.g., `form_core` requires no prior outputs, but `assemble_unit` depends on `shape_joint` and `form_core`).  
   - *Example*: In R01, `inspect` confirmed no prior outputs, enabling direct execution of `treat_core`.

2. **Sequential Processing with Prerequisites**  
   - Process steps in an order that satisfies dependencies:  
     - Core-related outputs (`form_core`, `treat_core`) → Joint shaping/activation (`shape_joint`, `activate_joint`) → Assembly (`assemble_unit`) → Calibration/tuning → Packaging → Delivery.  
     - *Example*: R05 required `treat_core`, `form_core`, `shape_joint`, and `assemble_unit` before submitting.  
   - *Failure Case*: R11 failed because `form_core` was executed without prior `treat_core` (though not strictly required, it highlights the need to follow logical dependencies).

3. **Submit Only When Target Requirements Are Met**  
   - Use `finish_work_order` for local outputs (e.g., `output:treat_core`) or `deliver` for product delivery after all required outputs are present.  
     - *Example*: R08 required `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` before delivery.  
   - *Failure Case*: R19 and R20 were rejected because prerequisites like `calibrate_bench` or `tune_unit` were missing during submission.

#### **Unresolved Cases**
- **Alternative Paths**: Some outputs (e.g., `output:activate_joint`) can be produced directly (R03) or via `shape_joint` (R04). However, no trajectories show conflicting dependencies, so this remains unresolved.  
- **Product Acceptance Rules**: The exact acceptance rules for `product-vela` or `delivered` are not explicitly defined in the data, though R08–R10 imply multiple steps are required.

#### **Key Constraints**
- **No Repeats**: Reusing completed operations (e.g., re-running `treat_core` after it’s already available) scraps the workpiece (R11).  
- **Work Units**: Prioritize steps with lower work-unit costs (e.g., `inspect` and `finish_work_order` cost 0 units).  

This skill ensures minimal calls, adherence to dependencies, and correct submission timing for both local and product targets.