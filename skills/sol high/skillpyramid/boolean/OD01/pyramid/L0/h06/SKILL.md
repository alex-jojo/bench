---
name: OD-od01-h06
description: |
  Use H06 to narrow the default
---

## Use H06 to narrow the default

All six facts are false in **H06**, so no condition can fire and the order takes the default. The rejected submission rules out **Free shipping** as the default. **Double points**, **CNY 20 off**, and **No promotion** are all still possible defaults.

For future orders where no condition fires, exclude Free shipping. It must belong to one of the three conditions, but **H06** does not identify that condition or establish when it wins.
