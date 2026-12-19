# Sorting and Searching Algorithms

Bubble, insertion, merge and quick sort plus linear and binary search, written from scratch in Python with no external libraries.

## Features
- Four sorts: bubble sort, insertion sort, merge sort, quick sort (each returns a new list)
- Two searches: linear search and binary search (returns -1 when not found)
- Time complexity noted in every docstring
- Self-test compares every sort with the built-in sorted() on 200+ random lists and edge cases

## How to run
Needs Python 3.8 or newer.

~~~
python algorithms.py
~~~

Expected output: All algorithm checks passed on 205 lists.

## Use in your own code
~~~
from algorithms import merge_sort, binary_search

numbers = merge_sort([5, 2, 9, 1])
print(binary_search(numbers, 9))   # 3
~~~
