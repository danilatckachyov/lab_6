object Main {
  def main(args: Array[String]): Unit = {
    println("=== Scala Функциональное Программирование ===")
    
    // Базовые операции
    BasicScala.main(Array())
    
    // Коллекции
    Collections.demonstrateCollections()
    
    // Обработка ошибок
    ErrorHandling.demonstrateErrorHandling()
    
    // Pattern matching
    PatternMatching.demonstratePatternMatching()
    
    // Spark (требует установленного Spark)
    // SparkExample.main(Array())
  }
}

