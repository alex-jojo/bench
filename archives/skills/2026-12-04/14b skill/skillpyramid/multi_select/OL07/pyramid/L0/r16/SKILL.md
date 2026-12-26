---
name: multi-select-ol07-r16
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `cross_city_move` is true, include **section e** with fields `relocation_contact` and `relocation_deadline` copied directly from the work order's reference. If `support_requested` is false, exclude any sections tied to relocation support (e.g., section f or g, if they exist). Sections a, b, and c are always required regardless of attributes.

**Evidence:**  
- In trajectory **R16**, `cross_city_move` was true, and **section e** was included (observed in the final draft). However, the `relocation_contact` field was incorrectly written as "Chris Lane" instead of "Jo Vale" from the work order, causing the task to fail. This confirms that **section e must be included** when `cross_city_move` is true but **field values must match the reference exactly**.  
- Sections a, b, and c were correctly included and rewarded (steps 1–3), indicating they are **always required**.  
- `support_requested` was false, but **no exclusion** of sections tied to support was observed (e.g., no attempt to write section f/g). This leaves unresolved whether such sections are conditionally required (e.g., only if `support_requested` is true).

**Unresolved Alternatives:**  
- The policy does not clarify whether `support_requested` affects section e's inclusion (it was included here despite `support_requested` being false).  
- No evidence rules out that sections d or f/g might be required under other attribute combinations.  

**Actionable Insight:**  
Always include sections a, b, c, and e when `cross_city_move` is true, but **verify field values against the work order's reference** to avoid errors like the incorrect `relocation_contact` in R16.
