"""Compare simulated waits and pure Python work. Real timings depend on your machine."""
import asyncio
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from statistics import median
from time import perf_counter, sleep

from gaibook.foundations.work import compute

JOBS = range(8)
WORKERS = 4


def fetch(i):
    sleep(0.04)
    return i


def pool_map(pool_type, job):
    with pool_type(max_workers=WORKERS) as pool:
        return list(pool.map(job, JOBS))


async def async_batch():
    limit = asyncio.Semaphore(WORKERS)

    async def fetch_one(i):
        async with limit:
            await asyncio.sleep(0.04)
            return i

    return await asyncio.gather(*(fetch_one(i) for i in JOBS))


def measure(label, run, expected):
    results = []
    for _ in range(3):
        start = perf_counter()
        got = run()
        results.append((perf_counter() - start) * 1000)
        if got != expected:
            raise RuntimeError(f"incorrect results for {label}")
    print(f"{label:18s} {median(results):8.1f} ms")


def main():
    wanted = list(JOBS)
    measure("wait / sequential", lambda: list(map(fetch, JOBS)), wanted)
    measure("wait / threads", lambda: pool_map(ThreadPoolExecutor, fetch), wanted)
    measure("wait / asyncio", lambda: asyncio.run(async_batch()), wanted)
    wanted = list(map(compute, JOBS))
    measure("cpu / sequential", lambda: list(map(compute, JOBS)), wanted)
    measure("cpu / threads", lambda: pool_map(ThreadPoolExecutor, compute), wanted)
    measure("cpu / processes", lambda: pool_map(ProcessPoolExecutor, compute), wanted)


if __name__ == "__main__":
    main()
