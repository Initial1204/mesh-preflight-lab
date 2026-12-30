# A fee-aware unit price for small print runs

Prepared by AI STL Generator with AI assistance. The worked example uses assumed USD prices. It is a check for a spreadsheet or quoting tool.

A client asks for three parts at a single unit price. The shop spends $6 per finished part and $2 on one parcel. The platform takes $0.30 per order plus 5% of the sale. The shop wants a 25% margin after fees.

## Two rounding rules

Let F = 3 × 6 + 2 + 0.30 = 20.30. At order value P the shop keeps 0.95P − F. To keep at least 0.25P, the minimum total is F / 0.70 = **$29.00**. At this price fees total $1.75 and profit is $7.25.

If the invoice can only contain three identical line items, $9.67 each produces $29.01. Rounding *down* to $9.66 gives $28.98, below the target. A quote can also allocate the extra cent across unequal lines: $9.67 + $9.67 + $9.66 = $29.00.

Use this standard-library Python check to compare larger runs. It rounds the total and uniform unit price independently, always upward.

```python
from decimal import Decimal as D, ROUND_CEILING

def cents(x):
    return x.quantize(D(".01"), rounding=ROUND_CEILING)

for n in (1, 3, 10, 50):
    raw = (D(6)*n + D("2.30")) / D(".70")
    print(n, cents(raw), cents(raw/n), cents(raw/n)*n)
```

| Order size | Minimum order | Uniform unit | Invoiced total |
| ---: | ---: | ---: | ---: |
| 1 | 11.86 | 11.86 | 11.86 |
| 3 | 29.00 | 9.67 | 29.01 |
| 10 | 89.00 | 8.90 | 89.00 |
| 50 | 431.86 | 8.64 | 432.00 |

Compare the order column with our [3D print pricing calculator](https://aistlgenerator.net/3d-print-pricing-calculator) by changing only the quantity. Its per-piece display is an average. Use the upward rounding rule above for a shop that requires identical prices.

The example assumes a continuous percentage fee, no tax and a single parcel. A provider that rounds fees by line or charges for shipping separately needs a different worksheet. For deriving production cost, see the [batch audit](README.md).
