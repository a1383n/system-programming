import multiprocessing
import threading
import time


def run_workers(workers):
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()


def run_shop(initial_stock, customers, use_lock):
    stock = initial_stock
    lock = threading.Lock()
    results = [False] * customers

    def buy(customer):
        nonlocal stock
        if stock > 0:
            time.sleep(0.02)
            stock -= 1
            results[customer] = True

    def try_buy(customer):
        if use_lock:
            with lock:
                buy(customer)
        else:
            buy(customer)

    title = "With lock" if use_lock else "Without lock"
    print(f"\n--- {title} ---")
    print(f"Initial stock: {initial_stock} | Customers: {customers}")

    workers = [
        threading.Thread(target=try_buy, args=(customer,))
        for customer in range(customers)
    ]
    run_workers(workers)

    for customer, bought in enumerate(results, start=1):
        status = "Success" if bought else "Failed"
        print(f"Customer {customer}: {status}")

    successful = sum(results)
    expected = min(initial_stock, customers)
    print(f"Successful purchases: {successful}")
    print(f"Final stock: {stock}")
    print("Error: No" if successful == expected else "Error: Yes")


def calculate():
    total = 0
    for number in range(3_000_000):
        total += number * number


def compare_methods():
    tasks = 4

    start = time.perf_counter()
    for _ in range(tasks):
        calculate()
    sequential = time.perf_counter() - start

    start = time.perf_counter()
    threads = [threading.Thread(target=calculate) for _ in range(tasks)]
    run_workers(threads)
    concurrent = time.perf_counter() - start

    start = time.perf_counter()
    processes = [multiprocessing.Process(target=calculate) for _ in range(tasks)]
    run_workers(processes)
    parallel = time.perf_counter() - start

    print("\nMethod                       | Seconds")
    print("-----------------------------|---------")
    print(f"Sequential                   | {sequential:.6f}")
    print(f"Concurrent (threading)       | {concurrent:.6f}")
    print(f"Parallel (multiprocessing)   | {parallel:.6f}")


def main():
    try:
        customers = int(input("Number of customers: "))
        initial_stock = int(input("Initial stock: "))
    except ValueError:
        print("Please enter whole numbers.")
        return

    if customers < 0 or initial_stock < 0:
        print("Numbers must be zero or positive.")
        return

    run_shop(initial_stock, customers, False)
    run_shop(initial_stock, customers, True)
    compare_methods()


if __name__ == "__main__":
    main()
