---
name: CO-co04-h02
description: |
  **Provisional Skill**:
---

```markdown
**Provisional Skill**:  
If the file path does not match condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`), **b** (starts with `sdk/tests/`), or contains any of **c**, **d**, or **e** (directories `generated`, `v2`, or `models` at any depth), assign the default label `@example/core`.  

**Observations from H02**:  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`  
- Fails **a** (directory after `sdk/src/` is `orders`, not `payments`).  
- Fails **b** (starts with `sdk/src/`, not `sdk/tests/`).  
- Fails **c**, **d**, **e** (no `generated`, `v2`, or `models` in the path).  
- Fails **f** (filename ends in `.ts`, not `.py`).  

**Conclusion**: The default `@example/core` applies here. The submission of `@example/quality` was incorrect because **b** (which maps to `@example/quality`) is not satisfied.  

**Unresolved Alternatives**:  
- No evidence yet confirms whether `@example/sdk-tooling` applies to paths with `v1` or `codecs` directories.  
- Further examples are needed to validate if `@example/sdk-tooling` is triggered by `v2`, `models`, or `generated` directories.
```
