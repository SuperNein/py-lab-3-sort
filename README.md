# Лабораторная работа 3
Алгоритмический мини-пакет (структуры данных и сортировки)

---

### Цели работы
- Изучить некоторые виды сортировок и структуры данных.
- Реализовать данные алгоритмы.
- Создать CLI для работы с реализованными алгоритмами.

---

### Структура проекта

```
lab-3-bash
│   .gitignore
│   .pre-commit-config.yaml
│   pyproject.toml
│   README.md
│   requirements.txt
│    
├───src
│   │   main.py
│   │   __init__.py
│   │   
│   ├───common
│   │       config.py
│   │       constants.py
│   │       __init__.py
│   │           
│   ├───dependencies
│   │       container.py
│   │       __init__.py
│   │           
│   ├───enums
│   │       stack_actions.py
│   │       __init__.py
│   │           
│   └───services
│           base.py
│           benchmark.py
│           cli_errors.py
│           console.py
│           generators.py
│           math_funcs.py
│           sort_funcs.py
│           stack.py
│           __init__.py
│           
└───tests
        tests_fact.py
        tests_fibo.py
        tests_sort.py
        tests_stack.py
        __init__.py
```

### Библиотеки

```
typer
sys
shlex
typing
logging
pytest
functools
```

---

### Документация

#### Установка и запуск

```
# Установка зависимостей
pip install -r requirements.txt

# Документация по командам
python -m src.main [COMMAND] --help

# Вызов команды
python -m src.main COMMAND [OPTIONS] [ARGS]... 

# Запуск интерактивного режима
python -m src.main run
```

#### Команды

```
# Интерактивный режим
run    # Запуск интерактивного режима
exit    # Прерывание интерактивного режима

# Математические функции
fact [OPTIONS] NUM    # Факториал числа. [-r] для рекурсивного вычисления.
fibo [OPTIONS] NUM    # Поиск числа Фибоначчи номера NUM. [-r] для рекурсивного вычисления.

# Сортировки
bubble [OPTIONS] NUMS...    # Сортировка bubble sort.
quick [OPTIONS] NUMS...    # Сортировка quick sort. 
count [OPTIONS] NUMS...    # Сортировка counting sort. 
radix [OPTIONS] NUMS...    # Сортировка radix sort. [-b BASE] для выбора основания.
bucket [OPTIONS] NUMS...    # Сортировка bucket sort вещественных чисел в пределе [0, 1). [-b BUCKETS] для выбора количества buckets.
heap [OPTIONS] NUMS...    # Сортировка heap sort. 

# Структуры данных (только в интерактивном режиме)
stack [OPTIONS] [ACTION]:[pop|peek|is-empty|len|min]    # Взаимодействие со стеком. Без аргументов и опций аналогично peek.
    Действия со стеком [ACTION]:
        pop    # Удаляет последний элемент из стека, возвращая в консоль.
        peek    # Показывает последний элемент стека.
        is-empty    # Возвращает True, если стек пустой, False иначе.
        len    # Возвращает длину стека.
        min    # Возвращает минимальный элемент стека.
    Опция push [-p INTEGER]:
        Добавляет число в стек. Выполняется первым приоритетом, если опция задана помимо основного действия.
        При отсутствии и опции, и действий выполняется peek. Однако, если опция задана без действий, выполняется только push.
```

- Для подробного описания конкретной команды в интерактивном режиме можно использовать `COMMAND --help`
- Математические функции и алгоритмы сортировок имеют опцию `-t`. При вызове команды с опцией выводится время работы алгоритма.

---

### Отчет по бенчмаркам

#### Списки на 100 элементов
```
Array size:  100
Seed:  78

====== Algorithm: bubble sort ======
	random_int: 0.7906 ms
	sorted: 0.5504 ms
	nearly_sorted_90%: 0.7993 ms
	nearly_sorted_75%: 1.0736 ms
	nearly_sorted_50%: 0.8737 ms
	many_duplicates: 0.745 ms
	reverse_sorted: 0.8496 ms

====== Algorithm: quick sort ======
	random_int: 0.2999 ms
	sorted: 1.1243 ms
	nearly_sorted_90%: 0.3401 ms
	nearly_sorted_75%: 0.2856 ms
	nearly_sorted_50%: 0.2643 ms
	many_duplicates: 0.0779 ms
	reverse_sorted: 1.0739 ms

====== Algorithm: counting sort ======
	random_int: 0.4217 ms
	sorted: 0.0434 ms
	nearly_sorted_90%: 0.0423 ms
	nearly_sorted_75%: 0.0409 ms
	nearly_sorted_50%: 0.041 ms
	many_duplicates: 0.0525 ms
	reverse_sorted: 0.0822 ms

====== Algorithm: radix sort ======
	random_int: 0.1823 ms
	sorted: 0.1003 ms
	nearly_sorted_90%: 0.0963 ms
	nearly_sorted_75%: 0.061 ms
	nearly_sorted_50%: 0.0581 ms
	many_duplicates: 0.0875 ms
	reverse_sorted: 0.08 ms

====== Algorithm: heap sort ======
	random_int: 0.26 ms
	sorted: 0.2761 ms
	nearly_sorted_90%: 0.2326 ms
	nearly_sorted_75%: 0.2341 ms
	nearly_sorted_50%: 0.2252 ms
	many_duplicates: 0.1997 ms
	reverse_sorted: 0.244 ms

====== Algorithm: bucket sort ======
	random_float: 0.0971 ms
```

#### Списки на 500 элементов
```
Array size:  500
Seed:  78

====== Algorithm: bubble sort ======
	random_int: 32.3742 ms
	sorted: 16.8878 ms
	nearly_sorted_90%: 20.3699 ms
	nearly_sorted_75%: 22.164 ms
	nearly_sorted_50%: 25.0759 ms
	many_duplicates: 28.0783 ms
	reverse_sorted: 55.8828 ms

====== Algorithm: quick sort ======
	random_int: 4.6615 ms
	sorted: 74.3827 ms
	nearly_sorted_90%: 7.9341 ms
	nearly_sorted_75%: 5.0422 ms
	nearly_sorted_50%: 3.9051 ms
	many_duplicates: 0.7427 ms
	reverse_sorted: 49.1563 ms

====== Algorithm: counting sort ======
	random_int: 1.2325 ms
	sorted: 0.214 ms
	nearly_sorted_90%: 0.3387 ms
	nearly_sorted_75%: 0.2248 ms
	nearly_sorted_50%: 0.2147 ms
	many_duplicates: 0.2571 ms
	reverse_sorted: 0.2156 ms

====== Algorithm: radix sort ======
	random_int: 0.5102 ms
	sorted: 0.3585 ms
	nearly_sorted_90%: 0.397 ms
	nearly_sorted_75%: 0.4038 ms
	nearly_sorted_50%: 0.422 ms
	many_duplicates: 0.465 ms
	reverse_sorted: 0.382 ms

====== Algorithm: heap sort ======
	random_int: 4.5962 ms
	sorted: 5.574 ms
	nearly_sorted_90%: 5.5809 ms
	nearly_sorted_75%: 5.1464 ms
	nearly_sorted_50%: 4.5953 ms
	many_duplicates: 12.269 ms
	reverse_sorted: 4.7253 ms

====== Algorithm: bucket sort ======
	random_float: 0.8695 ms
```

#### Списки на 900 элементов
```
Array size:  900
Seed:  78

====== Algorithm: bubble sort ======
	random_int: 106.639 ms
	sorted: 98.7472 ms
	nearly_sorted_90%: 131.9531 ms
	nearly_sorted_75%: 137.8438 ms
	nearly_sorted_50%: 85.3455 ms
	many_duplicates: 85.4313 ms
	reverse_sorted: 121.8492 ms

====== Algorithm: quick sort ======
	random_int: 3.0819 ms
	sorted: 83.1644 ms
	nearly_sorted_90%: 6.2054 ms
	nearly_sorted_75%: 4.3877 ms
	nearly_sorted_50%: 4.7861 ms
	many_duplicates: 0.4245 ms
	reverse_sorted: 86.4331 ms

====== Algorithm: counting sort ======
	random_int: 0.6887 ms
	sorted: 0.3883 ms
	nearly_sorted_90%: 0.3831 ms
	nearly_sorted_75%: 0.3791 ms
	nearly_sorted_50%: 0.4537 ms
	many_duplicates: 0.4481 ms
	reverse_sorted: 0.546 ms

====== Algorithm: radix sort ======
	random_int: 0.9142 ms
	sorted: 0.606 ms
	nearly_sorted_90%: 0.622 ms
	nearly_sorted_75%: 0.6336 ms
	nearly_sorted_50%: 0.6132 ms
	many_duplicates: 1.1255 ms
	reverse_sorted: 0.7571 ms

====== Algorithm: heap sort ======
	random_int: 2.9621 ms
	sorted: 3.2399 ms
	nearly_sorted_90%: 5.3009 ms
	nearly_sorted_75%: 3.2724 ms
	nearly_sorted_50%: 3.258 ms
	many_duplicates: 2.3831 ms
	reverse_sorted: 4.0489 ms

====== Algorithm: bucket sort ======
	random_float: 1.2875 ms
```

--- 

### Выводы

В ходе работы я научился:
- Использовать часто встречаемые методы сортировок
- Разрабатывать CLI с typer
- Работать с бенчмарками
