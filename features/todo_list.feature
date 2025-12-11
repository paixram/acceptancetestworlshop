Feature: Gestión de tareas en una lista To-Do

  Scenario: Agregar una tarea a la lista
    Given the to-do list is empty
    When the user adds a task "Comprar leche"
    Then the to-do list should contain "Comprar leche"

  Scenario: Listar todas las tareas en la lista
    Given the to-do list contains tasks
      | task          |
      | Comprar leche |
      | Pagar luz     |
    When the user lists all tasks
    Then the output should contain
      | task          |
      | Comprar leche |
      | Pagar luz     |

  Scenario: Marcar una tarea como completada
    Given the to-do list contains tasks with status
      | task          | status  |
      | Comprar leche | pending |
    When the user marks task "Comprar leche" as completed
    Then the task "Comprar leche" should be marked as completed

  Scenario: Borrar todas las tareas
    Given the to-do list contains tasks
      | task          |
      | Comprar leche |
      | Pagar luz     |
    When the user clears the to-do list
    Then the to-do list should be empty

  Scenario: Editar una tarea existente
    Given the to-do list contains a task "Comprar leche"
    When the user edits task "Comprar leche" to "Comprar pan"
    Then the to-do list should contain "Comprar pan"

  Scenario: Filtrar tareas completadas
    Given the to-do list contains tasks with status
      | task          | status    |
      | Comprar leche | completed |
      | Pagar luz     | pending   |
    When the user filters completed tasks
    Then the output should contain only
      | task          |
      | Comprar leche |