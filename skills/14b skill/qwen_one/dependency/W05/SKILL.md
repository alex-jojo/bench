

### Reusable Skill: Processing and Submission Workflow

#### **Supported Rules**
1. **Direct Output Production**  
   - If the required output is a single processing step (e.g., `output:treat_core`, `output:form_core`, etc.), perform the corresponding tool directly if it is not already present in the starting stock.  
   - Example: For target `output:treat_core`, run `treat_core` if not already present.

2. **Product/Delivery Acceptance Prerequisites**  
   - For product/delivery targets (e.g., `product-vela`, `delivered`), ensure **all outputs in the fixed acceptance rule** are completed. These typically include:  
     - Core processing (`form_core`, `treat_core`)  
     - Joint processing (`activate_joint`, `shape_joint`)  
     - Assembly (`assemble_unit`)  
     - Calibration (`calibrate_bench`)  
     - Tuning (`tune_unit`)  
     - Packaging (`package_unit`)  
   - Submit using the designated tool (`finish_work_order` or `deliver`) only after all prerequisites are met.

3. **Submission Tool Selection**  
   - Use `finish_work_order` for local targets (e.g., `output:assemble_unit`).  
   - Use `deliver` for product/delivery targets (e.g., `delivered`).

4. **Dependency Order**  
   - Core and joint processing must precede assembly and tuning.  
   - Calibration and packaging are typically final steps before delivery.

---

#### **Applicability**
- **Single-output targets**: Directly run the corresponding tool (e.g., `form_core` for `output:form_core`).  
- **Product/delivery targets**: Follow the fixed sequence of prerequisites (core → joint → assembly → calibration → tuning → packaging) and submit via `deliver`.

---

#### **Unresolved Cases**
- **Ambiguity in Acceptance Rules**: Some trajectories (e.g., R06, R08) suggest that `calibrate_bench` or `package_unit` may be optional for product acceptance, but this conflicts with other cases (e.g., R08 requiring all steps).  
- **Missing Prerequisites**: Failed cases (e.g., R11, R12) show that skipping steps like `form_core` or `shape_joint` leads to rejection, but explicit rules for dependencies are not provided in the context.

---

#### **Citations**
- Successful cases (R01–R04, R05–R08): Direct output production or full prerequisite chains.  
- Failed cases (R11–R12, R19–R20): Missing prerequisites or incomplete acceptance rules.  

**Note**: Always inspect available outputs and prerequisites before submission to avoid irreversible failures.