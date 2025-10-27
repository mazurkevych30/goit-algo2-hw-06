import json
import time
from tabulate import tabulate

from hyper_log_log import HyperLogLog

start = time.time()

unique_ips = set()

with open("data/lms-stage-access.log", "r", encoding="utf-8") as f:
    for line in f:
        try:
            record = json.loads(line)
            ip = record.get("remote_addr")
            if ip:
                unique_ips.add(ip)
        except json.JSONDecodeError:
            continue

set_time = time.time() - start

start = time.time()

hll = HyperLogLog(p=12)

with open("data/lms-stage-access.log", "r", encoding="utf-8") as f:
    for line in f:
        try:
            record = json.loads(line)
            ip = record.get("remote_addr")
            if ip:
                hll.add(ip)
        except json.JSONDecodeError:
            continue


estimated_cardinality = hll.count()

hll_time = time.time() - start


rows = [
    ["Унікальні елементи", len(unique_ips), f"{estimated_cardinality:.2f}"],
    ["Час виконання (сек.)", f"{set_time:.3f}", f"{hll_time:.3f}"],
]

print(
    tabulate(
        rows, headers=["Параметр", "Set (точний)", "HyperLogLog"], tablefmt="github"
    )
)
