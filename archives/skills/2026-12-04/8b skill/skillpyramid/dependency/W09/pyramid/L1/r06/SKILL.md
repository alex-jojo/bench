---
name: dependency-w09-r06
description: |
  Provisional Skill: **Product-Vela Completion via Joint Shaping and Bench Calibration**
---

### Provisional Skill: **Product-Vela Completion via Joint Shaping and Bench Calibration**

#### **Supported Rules**  
1. **Required Outputs**:  
   - `output:shape_joint` (shaped joint) and `output:calibrate_bench` (calibrated fixture) are necessary for product-vela acceptance.  
   - The `activated_joint` (from starting_stock) is already available, eliminating the need for `activate_joint`.  

2. **Processing Order**:  
   - **`treat_core`** must be executed first to produce the treated core (prerequisite for `form_core` and other workflows).  
   - **`shape_joint`** must follow inspection to ensure the treated core is available and validate the shaped joint.  
   - **`calibrate_bench`** must follow inspection to ensure the shaped joint is available and validate the calibrated fixture.  
   - **`finish_work_order`** is the final step for submission, requiring `shape_joint`, `calibrate_bench`, and `treat_core` to meet the product-vela acceptance rule.  

3. **Inspection Role**:  
   - Inspection (`inspect`) confirms the availability of `output:treat_core` after treatment, ensuring no missing prerequisites for subsequent steps.  
   - Inspection confirms the availability of `output:shape_joint` after shaping.  
   - Inspection confirms the availability of `output:calibrate_bench` after calibration.  

#### **Applicability**  
This sequence applies when:  
- The `activated_joint` is present in starting_stock.  
- The target is a **product-vela** requiring `shape_joint`, `calibrate_bench`, and `treat_core` as outputs.  
- No other unobserved dependencies (e.g., `form_core`, `package_unit`, or `tune_unit`) are required for this specific case.  

#### **Unresolved Cases**  
- **Alternative Path**: If `treat_core` were omitted, would the product-vela still qualify? The evidence does not confirm this, so it remains untested.  
- **Tool Substitution**: Could `deliver` replace `finish_work_order`? The trajectory explicitly uses `finish_work_order`, so this is untested.  

#### **Evidence Rules Out**  
- **Redundant Steps**: `activate_joint`, `assemble_unit`, and `treat_core` (if not required) are unnecessary here, as the starting_stock includes `activated_joint` and the required outputs are achieved via `shape_joint`, `calibrate_bench`, and `treat_core`.  
- **Order Dependency**: Reordering `treat_core` before `shape_joint` would fail, as the inspection step depends on the treated core being available.  

#### **Example Constraint**  
A single successful trajectory (e.g., this one) does not establish an "always" rule. For instance, if `treat_core` were removed, the product-vela might still qualify under different rules, but this case does not test that scenario.

```text
[reuse skill: treat-core-operation | when: treat_core needed | provides: treat_core]
