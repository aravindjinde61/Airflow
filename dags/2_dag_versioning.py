from airflow.sdk import dag, task

@dag(dag_id="versioned_dag")
def versioned_dag():

# need todefine type of task, either python or bash
    @task.python
    def my_task1():
        print("Hello, World!. It's my first DAG Task!")

    @task.python
    def my_task2():
        print("Hello, World!. It's my second DAG Task!")

    @task.python
    def my_task3():
        print("Hello, World!. It's my third DAG Task!")

    @task.python
    def my_task4():
        print("Hello, World!. It's my fourth DAG Task!")

# Define the order of execution of tasks
    task1 = my_task1()
    task2 = my_task2()
    task3 = my_task3()
    task4 = my_task4()

    task1 >> task2 >> task3 >> task4

# Instantiate the DAG
my_dag_instance = versioned_dag()