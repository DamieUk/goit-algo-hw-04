# goit-algo-hw-04

## Мета
Порівняти час виконання трьох алгоритмів сортування: вставками, злиттям і Timsort (вбудоване `sorted`). Подивитися на практиці, що Timsort реально швидший, бо поєднує злиття і вставки.

## Теорія (що очікуємо)
- Insertion Sort: у гіршому випадку `O(n^2)`, але на майже відсортованих даних може бути близько `O(n)`.
- Merge Sort: стабільно `O(n log n)`, але треба додаткова пам'ять.
- Timsort: у середньому `O(n log n)`, а на майже відсортованих масивах може бути близько `O(n)`; він використовує і злиття, і вставки.

## Реалізація
У `Task1.py` є реалізації `insertion_sort`, `merge_sort` і запуск замірів через `timeit`. Дані тестувалися на таких наборах:
- Random
- Sorted
- Reversed
- Nearly Sorted (десь 1% випадкових перестановок)

## Результати (timeit)
Середній час на одне сортування (секунди). Запуск: `python3 Task1.py`.

```
Dataset        Algorithm        Size   Time (s)
-----------------------------------------------
Random         Insertion Sort   300    0.000768
Random         Merge Sort       300    0.000234
Random         Timsort          300    0.000009
Random         Insertion Sort   1000   0.011968
Random         Merge Sort       1000   0.000937
Random         Timsort          1000   0.000046
Random         Insertion Sort   3000   0.114474
Random         Merge Sort       3000   0.003276
Random         Timsort          3000   0.000209
Sorted         Insertion Sort   300    0.000013
Sorted         Merge Sort       300    0.000163
Sorted         Timsort          300    0.000001
Sorted         Insertion Sort   1000   0.000059
Sorted         Merge Sort       1000   0.000617
Sorted         Timsort          1000   0.000005
Sorted         Insertion Sort   3000   0.000188
Sorted         Merge Sort       3000   0.002114
Sorted         Timsort          3000   0.000015
Reversed       Insertion Sort   300    0.001573
Reversed       Merge Sort       300    0.000171
Reversed       Timsort          300    0.000001
Reversed       Insertion Sort   1000   0.021739
Reversed       Merge Sort       1000   0.000624
Reversed       Timsort          1000   0.000004
Reversed       Insertion Sort   3000   0.216357
Reversed       Merge Sort       3000   0.002147
Reversed       Timsort          3000   0.000016
Nearly Sorted  Insertion Sort   300    0.000030
Nearly Sorted  Merge Sort       300    0.000173
Nearly Sorted  Timsort          300    0.000003
Nearly Sorted  Insertion Sort   1000   0.000336
Nearly Sorted  Merge Sort       1000   0.000708
Nearly Sorted  Timsort          1000   0.000017
Nearly Sorted  Insertion Sort   3000   0.002546
Nearly Sorted  Merge Sort       3000   0.002498
Nearly Sorted  Timsort          3000   0.000041
```

## Висновки
- Insertion Sort сильно гальмує на випадкових і зворотно відсортованих даних: на 3000 елементах він у десятки разів повільніший за Merge Sort. Це схоже на `O(n^2)` у гіршому випадку.
- Merge Sort працює стабільно як `O(n log n)`, але все одно повільніший за Timsort.
- Timsort найшвидший майже всюди, особливо на майже відсортованих масивах, бо там він близький до `O(n)`.
- Тому вбудовані `sorted`/`list.sort` зазвичай краще, ніж писати своє сортування.

## Як запустити
```
python3 Task1.py
```
