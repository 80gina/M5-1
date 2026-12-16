"""초기 버킷 수를 8로 둔 근거와, 키가 늘어도 조회 비용이 그대로인지 확인한다. 실행: python check_capacity.py"""
import time

import hash_map
from hash_map import HashMap


def fill(initial, count):
    """초기 버킷 수를 정해 count개를 넣고 (저장소, 확장 횟수)를 돌려준다."""
    hash_map.INITIAL_CAPACITY = initial
    store = HashMap()
    resizes = 0
    for i in range(count):
        before = store.capacity()
        store.put(f"user:{i}", "v")
        if store.capacity() != before:
            resizes += 1
    return store, resizes


def chain_stats(store):
    """가장 긴 체인과, 있는 키를 찾을 때의 평균 비교 횟수."""
    longest = 0
    compares = 0
    for i in range(store.capacity()):
        chain = store.buckets[i]
        n = 0 if chain is None else chain.length
        longest = max(longest, n)
        compares += n * (n + 1) // 2
    return longest, compares / store.size()


print("== 1. 초기 버킷 수 비교 (마지막 줄만 10000개)")
for count in (5, 100, 10000):
    print(f"-- 저장 {count}개")
    for initial in (1, 8, 64, 1024):
        store, resizes = fill(initial, count)
        print(f"초기 {initial:4d} → 확장 {resizes:2d}번, 최종 버킷 {store.capacity():5d}, 로드 팩터 {store.load_factor():.3f}")

print("== 2. 키가 늘 때 조회 비용 (초기 8)")
for count in (1000, 10000, 100000):
    store, _ = fill(8, count)
    longest, average = chain_stats(store)
    start = time.perf_counter()
    for i in range(1000):
        store.get(f"user:{i * (count // 1000)}")
    micro = (time.perf_counter() - start) / 1000 * 1_000_000
    print(f"키 {count:6d}개: 버킷 {store.capacity():6d}, 가장 긴 체인 {longest}, 평균 비교 {average:.2f}번, GET 한 번 약 {micro:.2f}µs")

hash_map.INITIAL_CAPACITY = 8
