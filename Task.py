from id_generator import id_generator


class Task:

    def __init__(self, task_id, description, urgency, importance, time_window, needed_skills):
        self.__check_init(task_id, description, urgency, importance, time_window, needed_skills)
        self.__task_id = task_id
        self.description = description
        self.urgency = urgency
        self.importance = importance
        self.time_window = time_window
        self.needed_skills = needed_skills

    @staticmethod
    def __check_init(task_id, description, urgency, importance, time_window, needed_skills):
        type_errors = [
            {"con": type(task_id) is int, "msg": {"key": "task_id", "value": task_id, "val_type": "int"}},
            {"con": type(description) is str,
             "msg": {"key": "description", "value": description, "val_type": "string"}},
            {"con": type(urgency) is int, "msg": {"key": "urgency", "value": urgency, "val_type": "int"}},
            {"con": type(importance) is int, "msg": {"key": "importance", "value": importance, "val_type": "int"}},
            {"con": isinstance(time_window, tuple),
             "msg": {"key": "time_window", "value": time_window, "val_type": "tuple"}},
            {"con": all([type(time) is int for time in time_window]),
             "msg": {"key": "time_window", "value": time_window, "val_type": "int", "msg_extra": "one of "}},
            {"con": isinstance(needed_skills, dict),
             "msg": {"key": "needed_skills", "value": needed_skills, "val_type": "dictionary"}},
        ]
        val_errors = [
            {"con": description != "",
             "msg": {"key": "description", "value": description, "msg": "should not be an empty string"}},
            {"con": urgency > 0, "msg": {"key": "urgency", "value": urgency, "msg": "should be greater then 0"}},
            {"con": importance > 0,
             "msg": {"key": "importance", "value": importance, "msg": "should be greater then 0"}},
            {"con": all([0 <= time <= 23 for time in time_window]),
             "msg": {"key": "time_window", "value": time_window, "msg": "is not between 0 and 23",
                     "msg_extra": "one of "}},
            {"con": len(needed_skills) > 0,
             "msg": {"key": "needed_skills", "value": needed_skills, "msg": "is empty"}},
        ]

        for err_index in range(max(len(type_errors), len(val_errors))):
            if len(type_errors) > err_index:
                if not type_errors[err_index]["con"]:
                    msg = type_errors[err_index]["msg"]

                    error_msg = msg['msg_extra'] if "msg_extra" in msg else ""
                    raise TypeError(
                        f"{error_msg}the {msg['key']} {msg['value']} is not of type {msg['val_type']}")
            if len(val_errors) > err_index:
                if not val_errors[err_index]["con"]:
                    msg = val_errors[err_index]["msg"]
                    error_msg = msg['msg_extra'] if "msg_extra" in msg else ""
                    raise ValueError(
                        f"{error_msg}the {msg['key']} {msg['value']} {msg['msg']}")

    @staticmethod
    def check_kwargs(**kwargs):
        valid_keys = {
            "description": str,
            "urgency": int,
            "importance": int,
            "time_window": tuple,
            "needed_skills": dict
        }
        for key in kwargs:
            if key not in valid_keys:
                raise Exception("key is non existent")
            if not isinstance(kwargs[key], valid_keys[key]):
                raise TypeError(f"the type of {key} is not the expected type {valid_keys[key]}")

    def __repr__(self):
        return f"Task ID: {self.__task_id}, Description: {self.description}, Urgency: {self.urgency}, Importance: {self.importance}, Time Window: {self.time_window}, Needed skills: {self.needed_skills}"

    def get_task_id(self):
        return self.__task_id
