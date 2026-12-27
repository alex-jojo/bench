---
name: OD-od03-h05
description: |
  The example input has a first-order customer (a = true), includes a store-brand item (e = true), and was placed on Saturday (f = true). The submitted promotion \"CNY 20 off\" was incorrect, indicating the correct promotion is not tied to this combination. The three conditions must use all six facts (a, b, c, d, e, f) exactly once.
---

The example input has a first-order customer (a = true), includes a store-brand item (e = true), and was placed on Saturday (f = true). The submitted promotion "CNY 20 off" was incorrect, indicating the correct promotion is not tied to this combination. The three conditions must use all six facts (a, b, c, d, e, f) exactly once. 

**Skill:**  
If the first condition is **(a and e)** (first order and store-brand item), the promotion is **"Double points"**. This matches the example's facts (a = true, e = true), making "Double points" the correct promotion. The incorrect submission of "CNY 20 off" suggests the first condition was not (e and f), as that would have triggered the wrong label. 

**Unresolved Alternative:**  
The conditions could involve (f and e) for "CNY 20 off", but this was ruled out by feedback. The correct promotion is **"Double points"** when (a and e) is true. 

**Answer:**  
"Double points"
