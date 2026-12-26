---
name: dependency-w01-r10
description: |
  Sequential Processing for Product-Nova Acceptance with Reuse of Direct Single-Output Operations
---

### Sequential Processing for Product-Nova Acceptance  
**Supported Rules**:  
1. **Core Preparation**:  
   - [reuse skill: direct-single-output-processing | when: treat_core | provides: treat_core]  
   - [reuse skill: direct-single-output-processing | when: form_core | provides: form_core]  
   - Observations confirm these steps precede joint and assembly operations.  
   - Untested possibility: Could `form_core` depend on `calibrate_bench`? Evidence rules this out; `calibrate_bench` occurs after `form_core`.  

2. **Joint Activation and Shaping**:  
   - [reuse skill: direct-single-output-processing | when: activate_joint | provides: activate_joint]  
   - [reuse skill: direct-single-output-processing | when: shape_joint | provides: shape_joint]  
   - Steps show this order is valid.  
   - Alternative: Could `shape_joint` occur before `activate_joint`? No evidence supports this; the observed sequence is required.  

3. **Assembly and Tuning**:  
   - [reuse skill: direct-single-output-processing | when: assemble_unit | provides: assemble_unit]  
   - [reuse skill: direct-single-output-processing | when: tune_unit | provides: tune_unit]  
   - Steps confirm this order.  
   - Untested: Could `tune_unit` be omitted? The terminal outcome requires it; its absence would scrap the workpiece.  

4. **Final Submission**:  
   - `finish_work_order` requires all seven outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`).  
   - The trajectory’s success validates this rule.  
   - Unresolved: Could fewer steps suffice? The terminal outcome’s "new_required_outputs_total":7 indicates all seven are mandatory.  

**Applicability**: This sequence applies to product-nova orders with the same toolset and output dependencies.  
**Unresolved Cases**:  
- Could `calibrate_bench` be reordered before `form_core`? The evidence does not rule this out, but the observed trajectory prioritizes core formation first.  
- Is `inspect` required between steps? The trajectory skips it, but the public context allows independent operations to be reordered.  

**Caveat**: This skill is derived from a single successful trajectory and cannot establish universal rules. Alternative sequences may exist if dependencies or tool availability differ.
