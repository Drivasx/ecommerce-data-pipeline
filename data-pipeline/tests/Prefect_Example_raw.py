
from prefect import flow, task


@task(name='say hello')
def say_hello(name:str = 'World'):
    message = f'Hello, {name}!'
    return message




@flow(name='hello-world-with-task', log_prints=True)
def hello_world_with_task():
    print('Flow started - about to run the task')
    print(f'{say_hello('David')}')
    return 'Function completed successfully'


if __name__ == '__main__':
    result = hello_world_with_task()
    print(f'Result: {result}')