---
name: dependency-w10-r06
description: |
  Provisional Skill: Assemble Product-Vela with Core and Joint Processing
---

### Provisional Skill: Assemble Product-Vela with Core and Joint Processing

**Established Rules from Observations:**  
- The `shape_joint` operation must precede `assemble_unit` to generate required intermediate outputs (`output:shape_joint` → `output:assemble_unit`).  
- `calibrate_bench` is required to validate fixture readiness before final submission.  
- Pre-existing `output:activate_joint`, `output:form_core`, and `output:treat_core` in starting_stock eliminate the need for their reprocessing.  
- Submission via `finish_work_order` confirms product-vela acceptance when all required outputs are available.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `package_unit` or `tune_unit` could substitute for `calibrate_bench` (no evidence of their relevance here).  
- **Ruled Out:** Repeating operations like `form_core` or `treat_core` (scrapping risk) since their outputs were already present in starting_stock.  

**Unresolved Cases:**  
- The exact acceptance rule for "product-vela" is not explicitly defined (assumed to require `assemble_unit`, `calibrate_bench`, and pre-existing core/joint outputs).  
- Alternative sequences (e.g., `calibrate_bench` before `shape_joint`) are untested but not explicitly prohibited by the evidence.  

**Preserved Explanations:**  
- Success depends on completing `shape_joint`, `assemble_unit`, and `calibrate_bench` in this order, leveraging pre-existing stock.  
- Avoid redundant processing of already-supplied outputs to conserve work units.
