import task_manager


def test_complete_task():
    my_task = task_manager.create_task("Проверить выполнение")
    task_manager.complete_task(my_task)
    assert my_task["done"] == True


def test_create_task():
    my_task = task_manager.create_task("Проверить создание")
    assert my_task["title"] == ("Проверить создание")
    assert my_task["done"] == False


def test_complete_by_number():
    first_task = task_manager.create_task("Прочитать главу")
    second_task = task_manager.create_task("Погулять")
    tasks = [first_task, second_task]
    result = task_manager.complete_by_number(tasks, "2")
    assert result == True
    assert second_task["done"] == True
    assert first_task["done"] == False


def test_complete_by_number_invalid_text():
    first_task = task_manager.create_task("Прочитать главу")
    second_task = task_manager.create_task("Погулять")
    tasks = [first_task, second_task]
    result = task_manager.complete_by_number(tasks, "кот")
    assert result == False
    assert second_task["done"] == False
    assert first_task["done"] == False


def test_complete_by_number_out_of_range():
    first_task = task_manager.create_task("Прочитать главу")
    second_task = task_manager.create_task("Погулять")
    tasks = [first_task, second_task]
    result = task_manager.complete_by_number(tasks, "3")
    assert result == False
    assert second_task["done"] == False
    assert first_task["done"] == False


def test_complete_by_number_zero():
    first_task = task_manager.create_task("Прочитать главу")
    second_task = task_manager.create_task("Погулять")
    tasks = [first_task, second_task]
    result = task_manager.complete_by_number(tasks, "0")
    assert result == False
    assert second_task["done"] == False
    assert first_task["done"] == False


def test_complete_by_number_empty_list():
    tasks = []
    result = task_manager.complete_by_number(tasks, "1")
    assert result == False
    assert tasks == []


if __name__ == "__main__":
    test_create_task()
    test_complete_task()
    test_complete_by_number()
    test_complete_by_number_invalid_text()
    test_complete_by_number_out_of_range()
    test_complete_by_number_zero()
    test_complete_by_number_empty_list()
    print("Все проверки пройдены")