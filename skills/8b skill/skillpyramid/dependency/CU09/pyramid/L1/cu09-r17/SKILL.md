---
name: sequential-component-installation-screen
description: |
  Installs screen component with prerequisite validation in a dependency chain
---

### Sequential Component Installation for Screen Readiness  
**Supported Rules:**  
1. **Dependency Chain:** Install components in the order `runtime → glyph → font → text → screen` to ensure prerequisites are met for each subsequent step. This sequence builds cumulative outputs (`runtime_ready`, `font_ready`, `text_ready`) that may be implicitly required for `screen_ready`.  
2. **Submission Condition:** Submit only when `screen_ready` is in `available_outputs` and all other required outputs (e.g., `font_ready`, `text_ready`) are present.  

**Observed Validity:**  
- The trajectory confirms that installing `runtime`, `glyph`, `font`, `text`, and `screen` in sequence produces the required `screen_ready` output without voiding the image.  
- Each step increases `available_outputs` and reduces `work_units`, aligning with the rule that installations must reuse existing outputs and avoid redundant steps.  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out installing `screen` earlier if dependencies (e.g., `text_ready`) are already fulfilled. However, this trajectory’s success does not confirm or deny this possibility.  
- **Prerequisite Independence:** The instructions state independent installations may be reordered, but this example assumes a dependency chain. Other sequences might work, but this requires testing.  

**Caveats:**  
- A single successful trajectory cannot establish an "always" rule (e.g., that this order is the only valid one).  
- Voiding the image occurs only if a component is reinstalled or a prerequisite is missing, which is avoided here by sequential installation.

## Workflow
1. [reuse skill: validate-component-prerequisites | when: installing glyph | provides: runtime_ready prerequisite check]  
2. Install `runtime` to produce `runtime_ready`.  
3. [reuse skill: validate-component-prerequisites | when: installing font | provides: glyph_ready prerequisite check]  
4. Install `glyph` to produce `glyph_ready`.  
5. [reuse skill: validate-component-prerequisites | when: installing font | provides: glyph_ready prerequisite check]  
6. Install `font` to produce `font_ready`.  
7. [reuse skill: validate-component-prerequisites | when: installing text | provides: font_ready prerequisite check]  
8. Install `text` to produce `text_ready`.  
9. [reuse skill: validate-component-prerequisites | when: installing screen | provides: text_ready prerequisite check]  
10. Install `screen` to produce `screen_ready`.  
11. Submit when `screen_ready` and all required outputs are in `available_outputs`.

## Verification
Check that `screen_ready` and all intermediate outputs (`runtime_ready`, `font_ready`, `text_ready`) are in `available_outputs` before submission. A failed prerequisite check triggers an immediate void.

## Constraints / Guardrails
- Must follow the dependency chain to avoid voiding the image.  
- Cannot skip prerequisite validation steps.  
- Reusing `validate-component-prerequisites` ensures consistency across all installation workflows.
