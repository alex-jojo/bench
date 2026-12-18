---
name: dependency-cu10-cu10-r08
description: |
  Provisional Skill: Export Prerequisite Dependency with Runtime Requirement
---

### Provisional Skill: Export Prerequisite Dependency with Runtime Requirement  
**Supported Rules:**  
- **Runtime Prerequisite Check:** Before installing `export_ready`, ensure `runtime_ready` is installed via `[reuse skill: install-runtime | when: runtime_ready required | provides: runtime_ready]`.  
- **Independent Installations:** Components like `layout_ready` may still require additional prerequisites beyond `runtime_ready`.  
- **Void Risk:** Installing `export_ready` with missing prerequisites (including unmet runtime dependencies) permanently voids the image.  

**Observations Established:**  
- The failure to install `export_ready` (step 6) confirms a **missing prerequisite** beyond listed dependencies (e.g., `preview_ready`, `pdf_ready`, or untested components).  
- The presence of `runtime_ready` (starting stock) is now explicitly validated through the `install-runtime` skill.  
- The trajectory rules out the possibility that `export_ready` only requires `runtime_ready` or other installed components.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** The exact missing prerequisite for `export_ready` remains unidentified (e.g., `preview_ready` or `pdf_ready` could be required).  
- **Order Dependency:** While the problem allows reordering, the failure suggests an untested interaction between installation sequence and prerequisites.  

**Preserved Alternatives:**  
- `export_ready` might depend on a component not installed in this trajectory (e.g., `pdf_ready`).  
- The failure could stem from a prerequisite not explicitly listed in the tool's description (e.g., a system-level dependency).  

**Applicability:** This skill applies to any work order requiring `export_ready`, emphasizing the need to validate `runtime_ready` via the centralized `install-runtime` skill before proceeding.  

# Install Export Prerequisite Dependency

## Purpose
Installs required dependencies for `export_ready`, including explicit validation of `runtime_ready` through the `install-runtime` skill.

## When to Use
Use this skill when `export_ready` requires `runtime_ready` (via `install-runtime`) and other components like `layout_ready` or `text_ready`.

## Inputs / Expected Context
- No specific inputs required beyond the initial image state.
- Assumes no pre-installed `runtime_ready` in starting_stock (though it may be present).

## Workflow
1. [reuse skill: install-runtime | when: runtime_ready required | provides: runtime_ready]  
2. Verify `runtime_ready` is in available_outputs.  
3. Proceed with installation of `export_ready` only if all prerequisites (including `runtime_ready`) are confirmed.  

## Verification
Check that `runtime_ready` appears in `available_outputs` after step 1, and that `export_ready` installation succeeds with all prerequisites met.

## Constraints / Guardrails
- Single-use: Installing `export_ready` with missing prerequisites (including unmet runtime dependencies) voids the image.  
- No work units consumed during `install-runtime` (per tool rules).  

## Output
Provides validated `runtime_ready` and ensures prerequisites for `export_ready` are met before installation.
