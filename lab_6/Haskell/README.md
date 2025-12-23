# Лабораторная работа 1: Введение в Haskell

## Структура файлов

- `basics.hs` - Базовый синтаксис и функции
- `recursion.hs` - Рекурсия
- `patterns.hs` - Pattern matching
- `higher_order.hs` - Функции высшего порядка
- `types.hs` - Алгебраические типы данных
- `main.hs` - Основной файл для запуска
- `Comparison.hs` - Файл для сравнительного анализа

## Компиляция и запуск

```bash
# Компиляция всех модулей
ghc -o haskell_demo main.hs basics.hs recursion.hs patterns.hs higher_order.hs types.hs

# Запуск
./haskell_demo

# Или использование интерпретатора
ghci
:load main.hs
main
```

## Запуск файла для сравнения

```bash
ghc -o comparison Comparison.hs
./comparison
```

