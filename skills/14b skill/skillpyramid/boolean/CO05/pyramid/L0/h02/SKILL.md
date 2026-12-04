---
name: CO-co05-h02
description: |
  **Skill:**
---

**Skill:**  
When a file path does not meet condition `a` (immediate `payments` directory after `sdk/src/` or `sdk/tests/`), `b` (starts with `sdk/tests/`), or any of `c`, `d`, or `e` (contains `generated`, `v2`, or `models` at any depth), the default team is **@example/core**.  

**Observations from H02:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`  
- **Condition a**: Fails (immediate directory is `orders`, not `payments`).  
- **Condition b**: Fails (starts with `sdk/src/`).  
- **Conditions c/d/e**: Fails (no `generated`, `v2`, or `models` in path).  
- **Filename**: Ends in `.ts`, not `.py` (condition f irrelevant).  

**Conclusion:**  
The file does not match any of the three conditions, so the **default** applies: **@example/core**. The submission `@example/sdk-tooling` was incorrect because the path lacks `generated`, `models`, or `v2` (which would trigger condition `c`, `e`, or `d`).  

**Unresolved Alternatives:**  
- If `@example/core` is not the default, other labels (e.g., `@example/quality`) might apply, but no evidence rules this out.  
- No historical feedback confirms the default label explicitly.  

**Future Guidance:**  
Default to **@example/core** when none of the conditions `a`, `b`, or `c/d/e` are met.
