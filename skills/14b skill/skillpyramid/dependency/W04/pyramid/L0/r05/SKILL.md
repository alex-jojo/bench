---
name: dependency-w04-r05
description: |
  Provisional Skill: Assemble Product-Luma via Core and Joint Processing
---

### Provisional Skill: Assemble Product-Luma via Core and Joint Processing

**Supported Rules & Observations**  
- **Core Processing Sequence**: `treat_core` → `form_core` (observed as prerequisites for core-related outputs).  
- **Joint Processing Sequence**: `activate_joint` → `shape_joint` (observed as prerequisites for joint-related outputs).  
- **Assembly Dependency**: `assemble_unit` requires all prior outputs (`output:treat_core`, `output:form_core`, `output:activate_joint`, `output:shape_joint`).  
- **Submission**: `finish_work_order` successfully completes the order when `assemble_unit` output is available, implying it satisfies the product-luma acceptance rule.  

**Applicability**  
- This sequence is valid for this instance’s product-luma target.  
- Independent operations (e.g., `calibrate_bench`, `tune_unit`) were not required here but may be necessary for other targets.  

**Unresolved Cases**  
- **Untested Possibilities**: Could `calibrate_bench` or `tune_unit` be optional for product-luma? Not ruled out by this evidence.  
- **Alternative Paths**: Reordering `activate_joint`/`shape_joint` with `form_core`/`treat_core` might be permissible if independent, but this trajectory’s success depends on the observed sequence.  

**Constraints**  
- Reusing outputs (e.g., `output:treat_core`) is allowed.  
- Repeating operations (e.g., `treat_core` again) would scrap the workpiece.  

This skill reflects the observed dependencies for this instance but does not claim exclusivity.
