---
name: dependency-cu05-cu05-r14
description: |
  Print Installation Prerequisites with Reused Base Dependencies
---

# Print Installation Prerequisites  

## Purpose  
Delegate foundational dependency chain installation to a shared skill and ensure print_ready is achievable through verified prerequisites.  

## When to Use  
When preparing to install the Print component after confirming the base runtime-glyph-font-text dependency chain is complete.  

## Inputs / Expected Context  
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`)  
- No prior installations of glyph, font, or text components  

## Workflow  
1. [reuse skill: runtime-glyph-font-text-chain | when: base dependencies needed | provides: text_ready]  
2. Install `install_print` to produce `print_ready`  
3. Submit once `print_ready` is confirmed  

## Verification  
- Confirm `text_ready` is present from the reused chain  
- Verify `print_ready` is achieved without voiding the image  
- Ensure no intermediate steps failed due to missing prerequisites  

## Constraints / Guardrails  
- Must complete the shared dependency chain before attempting print installation  
- Reuse `runtime_ready` if already present in `starting_stock` to avoid redundant installations  
- Do not proceed to print installation unless the shared chain is fully verified  

## Output  
`print_ready`, achievable only after successfully completing the runtime-glyph-font-text dependency chain through reuse reference
