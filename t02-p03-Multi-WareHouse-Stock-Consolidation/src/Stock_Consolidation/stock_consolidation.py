
warehouse_a = [
    ('SKU1', 10),
    ('SKU2', 0),
    ('SKU3', 5)
]

warehouse_b = [
    ('SKU1',4),
    ('SKU3', 7),
    ('SKU4', 9),
]

def consolidate_stock(warehouse_a ,warehouse_b,reorder_level):
    merged = dict(warehouse_a)

    for sku,quantity in warehouse_b:
        merged[sku] = merged.get(sku,0) + quantity

    low_stock = sorted(
        sku for sku,quantity in merged.items() if quantity <= reorder_level
    )

    return merged, low_stock

reorder_level = 7

merged_stock , low_stock = consolidate_stock(warehouse_a, warehouse_b, reorder_level)

print("Merged Stock:" , merged_stock)
print("Low Stock Items: " , low_stock)
