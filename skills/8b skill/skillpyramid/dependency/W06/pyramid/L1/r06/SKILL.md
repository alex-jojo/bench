---
name: dependency-w06-r06
description: |
  Execute joint shaping and calibration using direct tool execution when prerequisites are met
---

### Joint Shaping and Calibration Workflow  
**Supported Rules:**  
1. **Inspection Requirement:** After shaping the joint (`shape_joint`), an inspection (`inspect`) must confirm completion.  
2. **Calibration Precedence:** Calibration of the bench (`calibrate_bench`) must occur before final submission, though its direct role in product-vela remains untested.  

**Applicability:**  
Applies to work orders requiring `product-vela` with starting_stock containing an activated joint. Assumes inspection after joint shaping and calibration before submission.  

**Citations:**  
- Step 1 (`shape_joint`) and Step 2 (`inspect`) establish inspection as mandatory.  
- Step 3 (`calibrate_bench`) and Step 4 (`finish_work_order`) confirm calibration precedes submission.  

### Workflow  
1. [reuse skill: direct-tool-execution | when: shape_joint is in starting_stock | provides: shaped joint]  
2. Inspect the shaped joint to confirm completion.  
3. [reuse skill: direct-tool-execution | when: calibrate_bench is in starting_stock | provides: calibrated fixture]  
4. Submit the workpiece for final acceptance using `finish_work_order`.  

### Constraints / Guardrails  
- Requires starting_stock to contain all prerequisites for `shape_joint` and `calibrate_bench`.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Inspection is mandatory after joint shaping.  
- Calibration must occur before submission, though its direct role in product-vela remains untested.  
- Cannot be applied to tools requiring intermediate steps (e.g., `assemble_unit`).
