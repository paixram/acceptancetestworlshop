from behave import given, when, then

# Lista global para representar la lista de tareas
to_do_list = []

# ============================
# Escenario 1: Agregar una tarea
# ============================

@given('the to-do list is empty')
def step_impl(context):
    global to_do_list
    to_do_list = []

@when('the user adds a task "{task}"')
def step_impl(context, task):
    global to_do_list
    to_do_list.append({"description": task, "completed": False})

@then('the to-do list should contain "{task}"')
def step_impl(context, task):
    global to_do_list
    assert any(t["description"] == task for t in to_do_list), f'Task "{task}" not found'


# ============================
# Escenario 2: Listar todas las tareas
# ============================

@given('the to-do list contains tasks')
def step_impl(context):
    global to_do_list
    to_do_list = []
    for row in context.table:
        to_do_list.append({"description": row['task'], "completed": False})

@when('the user lists all tasks')
def step_impl(context):
    global to_do_list
    context.output = [t["description"] for t in to_do_list]

@then('the output should contain')
def step_impl(context):
    expected = [row['task'] for row in context.table]
    for task in expected:
        assert task in context.output, f'Task "{task}" not in output'


# ============================
# Escenario 3: Marcar una tarea como completada
# ============================

@given('the to-do list contains tasks with status')
def step_impl(context):
    global to_do_list
    to_do_list = []
    for row in context.table:
        status = row["status"]
        to_do_list.append({
            "description": row["task"],
            "completed": status == "completed"
        })

@when('the user marks task "{task}" as completed')
def step_impl(context, task):
    global to_do_list
    for t in to_do_list:
        if t["description"] == task:
            t["completed"] = True
            return

@then('the task "{task}" should be marked as completed')
def step_impl(context, task):
    global to_do_list
    for t in to_do_list:
        if t["description"] == task:
            assert t["completed"] is True
            return
    assert False, f'Task "{task}" not found'


# ============================
# Escenario 4: Borrar todas las tareas
# ============================

@when('the user clears the to-do list')
def step_impl(context):
    global to_do_list
    to_do_list.clear()

@then('the to-do list should be empty')
def step_impl(context):
    global to_do_list
    assert len(to_do_list) == 0


# ============================
# Escenario 5: Editar una tarea
# ============================

@given('the to-do list contains a task "{task}"')
def step_impl(context, task):
    global to_do_list
    to_do_list = [{"description": task, "completed": False}]

@when('the user edits task "{old_task}" to "{new_task}"')
def step_impl(context, old_task, new_task):
    global to_do_list
    for t in to_do_list:
        if t["description"] == old_task:
            t["description"] = new_task
            return


# ============================
# Escenario 6: Filtrar tareas completadas
# ============================

@when('the user filters completed tasks')
def step_impl(context):
    global to_do_list
    context.output = [t["description"] for t in to_do_list if t["completed"]]

@then('the output should contain only')
def step_impl(context):
    expected = [row['task'] for row in context.table]
    assert context.output == expected