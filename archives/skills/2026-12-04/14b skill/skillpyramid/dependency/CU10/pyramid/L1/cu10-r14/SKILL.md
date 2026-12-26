---
name: dependency-cu10-cu10-r14
description: |
  Print Installation Dependency with Prerequisite Verification
---

### Print Installation Dependency with Prerequisite Verification  

**Observed Rule**:  
This skill delegates to [reuse skill: prerequisite-verification-sequence | when: before install_print | provides: confirmed prerequisites] to validate dependencies. The shared sequence ensures `raster_ready` and other dependencies are present, avoiding irreversible image voiding during `install_print`.  

**Evidence**:  
- In trajectory **CU10-R14**, failure occurred due to unmet prerequisites for `print_ready` despite `runtime_ready` being available.  
- The shared sequence identifies missing dependencies like `raster_ready` before installation.  

**Untested Possibilities**:  
- Other dependencies (e.g., `export_ready`, `preview_ready`) may require additional verification, but the shared sequence handles core checks.  

**Alternative Explanations Preserved**:  
- The shared sequence may not fully account for edge cases like resource exhaustion, though this is rare.  

**Applicability**:  
This rule applies to work orders targeting `print_ready` where the [reuse skill: prerequisite-verification-sequence | when: before install_print | provides: confirmed prerequisites] confirms all dependencies are met before proceeding.  

## Purpose  
Ensure print component installation only occurs after verifying all required prerequisites are satisfied  

## When to Use  
Before executing `install_print` to confirm dependencies like `raster_ready` and `runtime_ready` are available  

## Inputs / Expected Context  
- available_outputs list  
- Target component: print_ready  
- Starting_stock state  
- Remaining work units  

## Workflow  
1. [reuse skill: prerequisite-verification-sequence | when: before install_print | provides: confirmed prerequisites]  
2. If prerequisites confirmed, execute `install_print` tool  
3. Verify `print_ready` appears in available_outputs  

## Verification  
Confirm `print_ready` is successfully installed without triggering image voiding conditions  

## Constraints / Guardrails  
- Always use [reuse skill: prerequisite-verification-sequence] before installation  
- Never install `print_ready` without confirmed prerequisites  
- Ensure work units are available before attempting installation  

## Output  
Confirmed installation of `print_ready` with all prerequisites validated
