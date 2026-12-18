---
name: dependency-cu06-cu06-r06
description: |
  Skill: Targeted Component Installation with Dependency Awareness
---

### Skill: Targeted Component Installation with Dependency Awareness  
**Supported Rules:**  
1. **Install Only Required Components:** Focus on the explicitly needed output (e.g., `glyph_ready`) and avoid installing unrelated components (e.g., `print_ready`) unless their dependencies are confirmed.  
2. **Check Prerequisites Before Installation:** Ensure all dependencies for a component are met before attempting installation. For example, `print_ready` may require specific pre-installed components not listed in the task.  
3. **Avoid Unnecessary Reordering:** Independent installations (e.g., `font_ready`, `screen_ready`) can be added but may introduce conflicts if not aligned with the task’s scope.  

**Observations:**  
- The task succeeded in producing `glyph_ready` (step 1) but failed later due to an irreversible failure during `install_print` (step 5).  
- The failure was attributed to a `missing_processing_prerequisite`, suggesting `print_ready` required unmet dependencies or incompatible co-installed components (e.g., `text_ready`, `screen_ready`).  
- The starting stock included `runtime_ready`, which may have been a hidden prerequisite for later steps, but its role in the failure is unconfirmed.  

**Unresolved Cases:**  
- **Untested Possibility:** The `print_ready` failure could stem from a dependency on an unstated component (e.g., `layout_ready` or `raster_ready`) or a conflict with `text_ready`.  
- **Evidence Rules Out:** Installing `glyph_ready` alone (without additional components) would not inherently cause failure, as it was successfully produced in step 1.  

**Preserved Alternatives:**  
- The task might have succeeded if `print_ready` was omitted, but this requires verifying if the original target (glyph_ready) was fully validated before the failed step.  
- The `runtime_ready` component’s role in the failure remains ambiguous, as it was already present in the starting stock.  

**Applicability:** This skill applies to workflows where the required output is singular and non-overlapping with optional components, ensuring minimal risk of dependency conflicts.

### Workflow  
1. [reuse skill: sequential-component-installation | when: runtime_required | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready]  
2. Confirm `available_outputs` includes `glyph_ready` before proceeding to target-specific steps.  

**Verification**  
Confirm `available_outputs` contains `glyph_ready` and any optional components installed in the specified order before proceeding to the target component.

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image.  
- The dependency chain (runtime → glyph → font → text → layout → pdf) is managed by the reused skill.  
- Optional components (export, preview, print, raster, screen) must be explicitly requested.  

**Output**  
A fully installed dependency chain up to `glyph_ready` with optional higher-level components ready for target-specific workflows.
