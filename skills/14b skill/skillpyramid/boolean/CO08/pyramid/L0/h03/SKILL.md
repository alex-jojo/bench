---
name: CO-co08-h03
description: |
  **Skill:**
---

**Skill:**  
If the file path contains the directory `codecs` at any depth, assign it to `@example/quality`.  

**Observations from H03:**  
- Path: `sdk/src/payments/v1/custom/codecs/refund_codec.ts` includes `codecs` in its directory structure.  
- Despite meeting condition `a` (immediate `payments` directory), the presence of `codecs` overrides the default, leading to `@example/quality`.  

**Unresolved Alternatives:**  
- No other examples confirm whether `codecs` is a universal indicator for `quality` or an isolated case.  
- The role of `v1`/`custom` directories remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize directory components like `codecs` over default assumptions when determining ownership.
