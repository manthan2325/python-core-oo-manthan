import tracemalloc

n = 1000000

# A. Using List

tracemalloc.start()

orders = []

for i in range(n):
    amount = i % 2000

    if amount > 1000:
        orders.append(amount)

total = sum(orders)

current, peak_list = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("List total:", total)
print("List memory:", peak_list / (1024 * 1024), "MB")


# B. Using Generator

tracemalloc.start()

def generate_orders():
    for i in range(n):
        amount = i % 2000

        if amount > 1000:
            yield amount

total = sum(generate_orders())

current, peak_generator = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("Generator total:", total)
print("Generator memory:", peak_generator / (1024 * 1024), "MB")