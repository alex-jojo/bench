---
name: OD-od10-h01
description: |
  **Skill:**
---

**Skill:**  
If a customer has **no prior orders (a)**, is a **regular customer (b=False)**, placed the order via **app (c)**, has a **subtotal ≥ CNY 200 (d)**, includes a **store-brand item (e)**, and ordered on a **weekday (f=False)**, then the **default promotion "No promotion"** applies.  

This observation rules out any promotion conditions that depend on **b (membership status)** or **f (weekend order)**, as both are false here. However, the three specific conditions (and their labels) remain untested, as the default was triggered. Future cases with these facts should default to "No promotion" unless additional conditions are confirmed.  

**Unresolved:** The exact three conditions and their corresponding promotions are unknown. This example only confirms the default applies when a, c, d, e are true and b, f are false.
