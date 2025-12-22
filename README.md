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
│           cli_errors.py
│           console.py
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

# Структуры данных
stack [OPTIONS] [NUM]    # Взаимодействие со стеком. [NUM] добавляет число в стек, выполняется первым приоритетом.
    Действия со стеком [-a ACTION]:
        -a push    # По умолчанию. ТОЛЬКО добавляет элемент в стек, если элемент передан.
        -a pop    # Удаляет последний элемент из стека, возвращая в консоль.
        -a peek    # Показывает последний элемент стека.
        -a is-empty    # Возвращает True, если стек пустой, False иначе.
        -a len    # Возвращает длину стека.
        -a min    # Возвращает минимальный элемент стека.
```

- Для подробного описания конкретной команды в интерактивном режиме можно использовать `COMMAND --help`

--- 

### Выводы

В ходе работы я научился:
- Использовать часто встречаемые методы сортировок
- Разрабатывать CLI с typer