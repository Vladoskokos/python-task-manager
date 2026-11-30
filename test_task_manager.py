import task_manager


def test_complete_task():
    my_task = task_manager.create_task("Проверить выполнение")
    task_manager.complete_task(my_task)
    assert my_task["done"] == True


def test_create_task():
    my_task = task_manager.create_task("Проверить создание")
    assert my_task["title"] == ("Проверить создание")
    assert my_task["done"] == False


if __name__ == "__main__":
    test_create_task()
    test_complete_task()
    print("Обе проверки пройдены")