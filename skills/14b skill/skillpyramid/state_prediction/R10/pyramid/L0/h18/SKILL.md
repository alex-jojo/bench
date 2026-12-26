---
name: state-prediction-r10-h18
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Skill:**  
When the inspection pair for a button has a specific relationship before the press, the button performs a predictable edit:  

1. **K1 (AB):**  
   - **If the relationship between A and B is indirect** (connected via other stations, e.g., A-D-C-B), **add track BD**.  
   - **If the relationship is disconnected** (no path exists between A and B), **add track AB**.  

2. **K2 (CD):**  
   - **If the relationship between C and D is direct** (track CD exists), **remove CD**.  
   - **If the relationship is indirect** (e.g., C-B-D), **remove track DE**.  

3. **K3 (BE):**  
   - **If the relationship between B and E is disconnected** (no path exists), **remove track BD**.  

**Evidence from Trajectory H18:**  
- **Step 1 (K1, indirect AB):** Added BD (trajectory ID H18, step 1).  
- **Step 5 (K1, disconnected AB):** Added AB (trajectory ID H18, step 5).  
- **Step 2 (K2, direct CD):** Removed CD (trajectory ID H18, step 2).  
- **Step 3 (K2, indirect CD):** Removed DE (trajectory ID H18, step 3).  
- **Step 4 (K3, disconnected BE):** Removed BD (trajectory ID H18, step 4).  

**Unresolved Cases:**  
- The rules for K2 and K3 edits (e.g., removing DE or BD) lack clear logical connection to the inspection pair. These may be context-specific or require further observations.  
- The same button (e.g., K1) performs different edits based on the relationship, as required by the problem's constraints.  

**Application:**  
For future tasks, classify the pre-press relationship of the inspection pair and apply the corresponding edit. This skill aligns with the observed trajectory and public feedback semantics.
