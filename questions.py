# questions.py. наша простенькая бд или как ее еще назвать. ну в общем вопросы лежат тут
QUESTIONS = [
    {
        "text": "Какой тип у значения 3.14?",
        "options": ["int", "float", "str", "bool"],
        "answer": 1,
    },
    {
        "text": "Какой тип у значения 42?",
        "options": ["int", "float", "str", "bool"],
        "answer": 0,
    },
    {
        "text": "Какой тип у значения 'hello'?",
        "options": ["int", "float", "str", "bool"],
        "answer": 2,
    },
    {
        "text": "Какой тип у значения True?",
        "options": ["int", "float", "str", "bool"],
        "answer": 3,
    },
    {
        "text": "Что выведет print(2 ** 3)?",
        "options": ["6", "8", "9", "5"],
        "answer": 1,
    },
    {
        "text": "Что выведет print(7 // 2)?",
        "options": ["3.5", "3", "4", "2"],
        "answer": 1,
    },
    {
        "text": "Что выведет print(7 % 2)?",
        "options": ["1", "2", "3", "0"],
        "answer": 0,
    },
    {
        "text": "Какой оператор проверяет равенство?",
        "options": ["=", "==", "!=", "=>"],
        "answer": 1,
    },
    {
        "text": "Какой тип у значения None?",
        "options": ["NoneType", "null", "void", "bool"],
        "answer": 0,
    },
    {
        "text": "Что делает len('Python')?",
        "options": ["Возвращает 5", "Возвращает 6", "Возвращает 7", "Ошибка"],
        "answer": 1,
    },
    {
        "text": "Как взять последний элемент списка lst?",
        "options": ["lst[0]", "lst[-1]", "lst[last]", "lst.end()"],
        "answer": 1,
    },
    {
        "text": "Кортеж (tuple) изменяем?",
        "options": ["Да", "Нет", "Только числа", "Только строки"],
        "answer": 1,
    },
    {
        "text": "Какой метод добавляет элемент в конец списка?",
        "options": ["add()", "append()", "push()", "insert()"],
        "answer": 1,
    },
    {
        "text": "Что вернёт 'abc'.upper()?",
        "options": ["'abc'", "'ABC'", "'Abc'", "Ошибка"],
        "answer": 1,
    },
    {
        "text": "Что выведет print(10 > 5)?",
        "options": ["True", "False", "10", "5"],
        "answer": 0,
    },
    {
        "text": "Какое ключевое слово создаёт функцию?",
        "options": ["func", "def", "function", "lambda"],
        "answer": 1,
    },
    {
        "text": "Какое ключевое слово возвращает значение из функции?",
        "options": ["yield", "print", "return", "break"],
        "answer": 2,
    },
    {
        "text": "Что делает range(3)?",
        "options": ["[1,2,3]", "[0,1,2]", "[0,1,2,3]", "[3]"],
        "answer": 1,
    },
    {
        "text": "Что выведет print('a' + 'b')?",
        "options": ["ab", "a b", "a+b", "Ошибка"],
        "answer": 0,
    },
    {
        "text": "Что выведет print(bool(0))?",
        "options": ["True", "False", "0", "None"],
        "answer": 1,
    },
    {
        "text": "Что будет при lst[10] в списке из 3 элементов?",
        "options": ["None", "IndexError", "0", "Последний элемент"],
        "answer": 1,
    },
    {
        "text": "Какой тип у {'a': 1}?",
        "options": ["list", "tuple", "dict", "set"],
        "answer": 2,
    },
    {
        "text": "Что выведет print(len([1, 2, 3]))?",
        "options": ["2", "3", "4", "Ошибка"],
        "answer": 1,
    },
    {
        "text": "Что делает 'int' в int('5')?",
        "options": ["Сложение", "Приведение типа", "Проверка", "Удаление"],
        "answer": 1,
    },
    {
        "text": "В Python типизация:",
        "options": ["утиная", "статическая", "динамическая", "строгая и статическая"],
        "answer": 2,
    },
]