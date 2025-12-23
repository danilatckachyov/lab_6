# Лабораторная работа 4: Scala и большие данные

## Структура файлов

- `BasicScala.scala` - Базовый синтаксис Scala
- `Collections.scala` - Работа с коллекциями
- `ErrorHandling.scala` - Обработка ошибок с Option/Either
- `PatternMatching.scala` - Pattern matching
- `SparkExample.scala` - Примеры работы с Apache Spark
- `Comparison.scala` - Файл для сравнительного анализа
- `Main.scala` - Основной файл
- `build.sbt` - Конфигурация проекта

## Компиляция и запуск

```bash
# Компиляция проекта
sbt compile

# Запуск отдельных модулей
sbt "runMain BasicScala"
sbt "runMain Collections"
sbt "runMain ErrorHandling"
sbt "runMain PatternMatching"
sbt "runMain Comparison"

# Запуск основного файла
sbt "runMain Main"

# Запуск Spark примера (требует установленного Spark)
sbt "runMain SparkExample"
```

## Требования

- Scala 2.13+
- sbt
- Java 11+ (для Spark)

