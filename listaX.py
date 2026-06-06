import time
import random
import statistics
import sys

sys.setrecursionlimit(500_000)

#ALGORITMOS

def insertion_sort(arr):
    a = arr[:]
    trocas = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
            trocas += 1
        a[j + 1] = key
        trocas += 1
    return a, trocas


def merge_sort(arr):
    movs = [0]

    def _sort(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left = _sort(a[:mid])
        right = _sort(a[mid:])
        return _merge(left, right)

    def _merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i]); i += 1
            else:
                result.append(right[j]); j += 1
            movs[0] += 1
        while i < len(left):
            result.append(left[i]); i += 1; movs[0] += 1
        while j < len(right):
            result.append(right[j]); j += 1; movs[0] += 1
        return result

    return _sort(arr[:]), movs[0]


def quick_sort(arr):
    trocas = [0]

    def _partition(a, lo, hi):
        pivot = a[hi]
        i = lo - 1
        for j in range(lo, hi):
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
                trocas[0] += 1
        a[i + 1], a[hi] = a[hi], a[i + 1]
        trocas[0] += 1
        return i + 1

    def _quick(a, lo, hi):
        if lo < hi:
            p = _partition(a, lo, hi)
            _quick(a, lo, p - 1)
            _quick(a, p + 1, hi)

    a = arr[:]
    _quick(a, 0, len(a) - 1)
    return a, trocas[0]



#MEDIÇÃO

TAMANHOS   = [1_000, 10_000, 100_000]
REPETICOES = 3
TIMEOUT    = 300  #5min

random.seed(42)
vetores = {n: [random.randint(1, 10 * n) for _ in range(n)] for n in TAMANHOS}

ALGORITMOS = [
    ("Insertion Sort", "O(n²)",          insertion_sort),
    ("Merge Sort",     "O(n log n)",     merge_sort),
    ("Quick Sort",     "O(n²) pior caso",quick_sort),
]

print(f"\n{'Algoritmo':<16} {'Complexidade':<16} {'n':>7}  "
      f"{'Exec1(s)':>10} {'Exec2(s)':>10} {'Exec3(s)':>10} "
      f"{'Média(s)':>10} {'DesvPad(s)':>11} {'Trocas/Movs':>13}")
print("-" * 100)

for nome, complexidade, fn in ALGORITMOS:
    for n in TAMANHOS:
        tempos = []
        trocas_val = None
        abortado = False

        for _ in range(REPETICOES):
            entrada = vetores[n][:]
            t0 = time.perf_counter()
            _, t = fn(entrada)
            elapsed = time.perf_counter() - t0

            if elapsed > TIMEOUT:
                abortado = True
                break

            tempos.append(elapsed)
            trocas_val = t

        if abortado:
            print(f"{nome:<16} {complexidade:<16} {n:>7}  "
                  f"{'N/C':>10} {'N/C':>10} {'N/C':>10} "
                  f"{'N/C':>10} {'N/C':>11} {'N/C':>13}")
        else:
            media  = statistics.mean(tempos)
            desvio = statistics.stdev(tempos) if len(tempos) > 1 else 0.0
            print(f"{nome:<16} {complexidade:<16} {n:>7}  "
                  f"{tempos[0]:>10.6f} {tempos[1]:>10.6f} {tempos[2]:>10.6f} "
                  f"{media:>10.6f} {desvio:>11.6f} {trocas_val:>13}")