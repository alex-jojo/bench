

### Reusable Skill: **Processing Dependency and Acceptance Rule Inference**

#### **Rules & Applicability**
1. **Target-Specific Output Requirements**  
   - Each work order requires **specific outputs** (e.g., `output:treat_core`, `product-nova`).  
   - **Local targets** (e.g., `output:treat_core`) require only the named output.  
   - **Product/delivery targets** (e.g., `product-nova`, `delivered`) require **all outputs in their fixed acceptance rules** (e.g., `output:form_core`, `output:shape_joint`, `output:assemble_unit`, etc.).  

2. **Prerequisite-Driven Processing Order**  
   - **No redundant operations**: Reusing existing outputs (e.g., `output:activate_joint` in `R04`) skips unnecessary steps.  
   - **Sequential dependencies**:  
     - Core-related outputs (e.g., `form_core`, `treat_core`) must be completed **before** joint or assembly steps.  
     - Calibration (`calibrate_bench`) and shaping (`shape_joint`) are prerequisites for assembly (`assemble_unit`).  
     - Packaging (`package_unit`) and tuning (`tune_unit`) are typically final steps for product/delivery targets.  

3. **Submission Tool Selection**  
   - Use `finish_work_order` for **local targets** or **product acceptance**.  
   - Use `deliver` for **delivery targets** (e.g., `delivered`).  

4. **Inspection for Prerequisite Validation**  
   - Always **inspect** after critical steps to confirm required outputs are present and prerequisites are met (e.g., `R11` failed due to missing `form_core` before `assemble_unit`).  

---

#### **Counterexamples & Resolved Conflicts**
- **Failure Cases** (`R11`, `R12`, `R13`):  
  - Attempting `assemble_unit` without prior `form_core` or `calibrate_bench` caused irreversible failure.  
  - **Rule**: `assemble_unit` requires `form_core`, `calibrate_bench`, and `shape_joint` to be completed first.  

- **Success Cases** (`R05`, `R08`):  
  - Full product acceptance required **all intermediate outputs** (e.g., `form_core`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`).  
  - **Rule**: Product targets demand **all outputs in their acceptance rule** (e.g., `product-nova` requires `form_core`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`).  

---

#### **Unresolved Alternatives**
- **Ambiguous Dependencies**:  
  - `tune_unit` and `package_unit` order: Some trajectories (e.g., `R05`, `R08`) place `tune_unit` before `package_unit`, while others (e.g., `R10`) do not.  
  - **Pending Validation**: Need more data to confirm if `tune_unit` is strictly required for delivery or if it’s optional in some contexts.  

- **Redundant Inspections**:  
  - `R01` and `R02` used `inspect` before and after processing. However, `inspect` only reports state, not validates prerequisites.  
  - **Unclear**: Whether `inspect` is mandatory between steps or optional for efficiency.  

---

#### **Action Plan for Future Tasks**
1. **Identify Target Output**: Determine if it’s a local output (e.g., `output:treat_core`) or a product/delivery target (e.g., `product-nova`).  
2. **Map Required Outputs**: Use prior examples to infer the fixed acceptance rule (e.g., `product-nova` → `form_core`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`).  
3. **Sequence Processing**:  
   - Complete core-related steps first (`form_core`, `treat_core`).  
   - Proceed to joint shaping and calibration.  
   - Finalize with assembly, tuning, and packaging.  
4. **Validate with Inspection**: Confirm all required outputs are present before submission.  
5. **Submit Correctly**: Use `finish_work_order` for local/product targets or `deliver` for delivery targets.  

**Note**: If a step fails due to missing prerequisites, **abort** and revisit the sequence. Do not repeat failed operations.