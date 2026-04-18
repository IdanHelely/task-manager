import copy
from ADTs import Stack, MyQueue
from Task import Task
from Worker import Worker
from id_generator import id_generator


class TaskScheduler:
    def __init__(self):
        self.__tasks = Stack()
        self.__workers = MyQueue()
        self.__completed_tasks = Stack()
        pass

    def add_task(self, task):
        if not isinstance(task, Task):
            raise TypeError(f"task {task} is not of type Task")
        new_tasks = Stack()
        added_new_task = False
        while not self.__tasks.is_empty():
            current_task = self.__tasks.pop()
            con1 = current_task.urgency == task.urgency
            con2 = current_task.importance == task.importance
            con3 = current_task.time_window[0] == task.time_window[0]

            if not added_new_task and (
                    current_task.urgency < task.urgency or (con1 and current_task.importance < task.importance) or (
                    con1 and con2 and current_task.time_window[0] > task.time_window[0]) or (
                            con1 and con2 and con3 and current_task.time_window[
                        1] > task.time_window[1])):
                new_tasks.push(task)
                added_new_task = True
            new_tasks.push(current_task)
        if not added_new_task:
            new_tasks.push(task)

        while not new_tasks.is_empty():
            self.__tasks.push(new_tasks.pop())

    def add_worker(self, worker):
        self.__workers.enqueue(worker)

    def allocate_task(self):
        if self.__tasks.is_empty() or self.__workers.is_empty():
            return

        current_task = self.__tasks.pop()
        task_finished = False
        for worker in self.workers_gen():
            if not task_finished and worker.test_needed_skills(current_task.needed_skills) and worker.test_time_frame(
                    current_task.time_window):
                self.__completed_tasks.push(current_task)
                task_finished = True

        if not task_finished:
            self.__tasks.push(current_task)

    def update_task(self, task_id, **kwargs):
        if type(task_id) is not int:
            TypeError(f"the task id {task_id} is not of type int")

        updated = False
        new_tasks = Stack()

        while not self.__tasks.is_empty():
            current_task = self.__tasks.pop()
            if current_task.get_task_id() == task_id:
                current_task.check_kwargs(**kwargs)
                current_task.__dict__.update(kwargs)
                updated = True
            new_tasks.push(current_task)

        while not new_tasks.is_empty():
            self.__tasks.push(new_tasks.pop())

        if not updated:
            raise Exception("task id non existent")

    def completed_tasks_gen(self):
        completed_tasks_copy = copy.deepcopy(self.__completed_tasks)

        while not completed_tasks_copy.is_empty():
            yield completed_tasks_copy.pop()

    def workers_gen(self):
        if self.__workers.is_empty():
            return

        for _ in range(len(self.__workers)):
            current_worker = self.__workers.dequeue()
            self.__workers.enqueue(current_worker)
            yield current_worker

    def undo_task(self):
        if self.__completed_tasks.is_empty():
            print("No tasks to undo.")
            return
        self.__tasks.push(self.__completed_tasks.pop())

    def promote_senior(self):
        if self.__workers.is_empty():
            return
        # print(self.__workers)
        current_worker = self.__workers.dequeue()
        current_worker.update_salary(1000)
        self.__workers.enqueue(current_worker)
        # print(self.__workers)

    def yearly_update(self):
        for _ in range(len(self.__workers)):
            current_worker = self.__workers.dequeue()
            current_worker.upgrade_skills_by_1()
            self.__workers.enqueue(current_worker)

    def peek_task(self):
        if self.__tasks.is_empty():
            print("No tasks in waiting tasks.")
        else:
            return self.__tasks.peek()

    def get_tasks(self):
        return self.__tasks
