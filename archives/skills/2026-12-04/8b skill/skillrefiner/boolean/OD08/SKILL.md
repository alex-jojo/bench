checkout-promotion

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.

### Condition Order:
1. If **app (c)** is true → **CNY 20 off**
2. Else if **weekend (f)** is true → **CNY 20 off**
3. Else if **store-brand (e)** is true → **Free shipping**
4. Else if **subtotal ≥200 (d)** is true → **Free shipping**
5. Else if **first order (a)** or **member (b)** or **app (c)** are all false → **No promotion**

### Default:
If all three conditions (a, b, c) are false, apply **No promotion**.