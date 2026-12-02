---
name: state-prediction-tk03-h12
description: |
  **Skill:**
---

**Skill:**
The trajectory H12 establishes that:
- **V1 (A-B)**: 
  - EQUAL (A=B): A+1, B-1, C-1, D 0.
  - HIGH (A>B): A+1, B 0, C 0, D 0.
- **V2 (B-C)**: 
  - LOW (B<C): B-1, C+1.
- **V3 (C-D)**: 
  - HIGH (C>D): C-1, D 0.
Untested cases include V1's LOW (A<B), V2's HIGH (B>C) and EQUAL (B=C), and V3's LOW (C<D). These remain possible but not confirmed by the given data.
