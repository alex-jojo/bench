---
name: dependency-cu08-cu08-r06
description: |
  Verifies Print installation prerequisites after core components are installed
---

### Dependency Verification for Print Installation  

**Purpose**  
Confirms that Print component installation meets all required prerequisites after core components are installed.  

**When to Use**  
When installing Print or similar components that depend on foundational elements like Layout, Export, or other derived outputs.  

**Inputs / Expected Context**  
- `sequential-component-installation` must have completed successfully  
- Available work units for installation steps  
- No prior installation of Print or dependent components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: installing core components | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Verify `layout_ready` and `pdf_ready` are in `available_outputs`  
3. If prerequisites are met, proceed to install `print_ready` using `install_print`  
4. If prerequisites are missing, fail installation to preserve image integrity  

**Verification**  
Confirm `print_ready` is installed only after all shared components and required dependencies are available.  

**Constraints / Guardrails**  
- Strict dependency validation: missing prerequisites cause irreversible failure  
- Cannot install Print without `layout_ready` or `pdf_ready`  
- Reuse of `sequential-component-installation` ensures foundational components are installed first  

**Output**  
`print_ready` installed if all prerequisites are satisfied, otherwise image voided
