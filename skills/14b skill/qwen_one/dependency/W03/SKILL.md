

### Reusable Skill: Processing Dependencies and Product Acceptance Rules

#### **Core Rules**
1. **Single-Output Targets**  
   - Directly execute the tool that produces the required output if it is not already present in `starting_stock`.  
   - Example: To produce `output:treat_core` (R01), run `treat_core` directly.  

2. **Product Acceptance**  
   - **Product-luma** requires:  
     `output:treat_core`, `output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`.  
   - **Product-solis** requires:  
     `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`.  
   - **Delivered products** require all outputs for the corresponding product type plus `output:package_unit` (R08).  

3. **Prerequisite Dependencies**  
   - `form_core` requires `treat_core` (R02, R05).  
   - `assemble_unit` requires `activate_joint`, `shape_joint`, and `form_core` (R05, R08).  
   - `package_unit` requires `assemble_unit` and `tune_unit` (R08).  

4. **Submission Tools**  
   - Use `finish_work_order` for local outputs (e.g., `output:treat_core`).  
   - Use `deliver` for product delivery (R08).  

#### **Workflow**  
1. **Inspect** to confirm available outputs and completed operations.  
2. **Execute missing prerequisites** in order, ensuring dependencies are met (e.g., `treat_core` → `form_core` → `assemble_unit`).  
3. **Submit** using the correct tool once all required outputs are completed.  

#### **Unresolved Cases**  
- **Product-luma** vs. **Product-solis**: Acceptance rules are distinct but not explicitly defined in the data.  
- **Tuning and Packaging**: Their role in product delivery is implied but not universally required (e.g., R08 includes `package_unit`, but R05 does not).  

#### **Counterexamples**  
- **Failure in R11**: Attempting `form_core` without `treat_core` in `starting_stock` caused a `missing_processing_prerequisite` error.  
- **Failure in R18**: Submitting `finish_work_order` before completing `assemble_unit` resulted in `publication_rejected`.  

This skill ensures minimal calls by prioritizing direct execution of required steps while respecting dependencies and submission rules.