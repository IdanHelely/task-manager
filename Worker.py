from astropy.cosmology import available


class Worker:
    def __init__(self, worker_id, name, skills, availability, salary):
        self.__check_init(worker_id, name, skills, availability, salary)
        self.worker_id = worker_id
        self.name = name
        self.skills = skills
        self.availability = availability
        self.salary = salary
        pass

    @staticmethod
    def __check_init(worker_id, name, skills, availability, salary):
        type_errors = [
            {"con": type(worker_id) is int, "msg": {"key": "worker_id", "value": worker_id, "val_type": "int"}},
            {"con": type(name) is str, "msg": {"key": "name", "value": name, "val_type": "string"}},
            {"con": isinstance(skills, dict), "msg": {"key": "skills", "value": skills, "val_type": "dictionary"}},
            {"con": isinstance(availability, list),
             "msg": {"key": "availability", "value": availability, "val_type": "tuple"}},
            {"con": all([isinstance(time_frame, tuple) for time_frame in availability]),
             "msg": {"key": "time_window", "value": availability, "val_type": "tuple", "msg_extra": "one of "}},
            {"con": type(salary) is int, "msg": {"key": "salary", "value": salary, "val_type": "int"}},
        ]

        val_errors = [
            {"con": name != "",
             "msg": {"key": "name", "value": name, "msg": "should not be an empty string"}},
            {"con": len(skills) > 0,
             "msg": {"key": "skills", "value": skills, "msg": "is empty"}},

            {"con": all([len(time_frame) == 2 for time_frame in availability]),
             "msg": {"key": "time_window", "value": availability, "msg": "is not the len of 2",
                     "msg_extra": "the len of one of "}},
            {"con": all([0 <= time_frame[0] <= 23 or 0 <= time_frame[1] <= 23 for time_frame in availability]),
             "msg": {"key": "availability", "value": availability, "msg": "is not between 0 and 23",
                     "msg_extra": "one of "}},
            {"con": salary > 0, "msg": {"key": "salary", "value": salary, "msg": "should be greater then 0"}},
        ]

        for err_index in range(max(len(type_errors), len(val_errors))):
            if len(type_errors) > err_index:
                if not type_errors[err_index]["con"]:
                    msg = type_errors[err_index]["msg"]
                    error_msg = msg["msg_extra"] if "msg_extra" in msg else ""
                    raise TypeError(
                        f"{error_msg}the {msg['key']} {msg['value']} is not of type {msg['val_type']}")
            if len(val_errors) > err_index:
                if not val_errors[err_index]["con"]:
                    msg = val_errors[err_index]['msg']
                    error_msg = msg['msg_extra'] if "msg_extra" in msg else ""
                    raise ValueError(
                        f"{error_msg}the {msg['key']} {msg['value']} {msg['msg']}")

    def __repr__(self):
        return f"Worker ID: {self.worker_id}, Name: {self.name}, Skills: {self.skills}, Availability: {self.availability}, Salary: {self.salary}"

    def update_salary(self, additional_salary):
        if type(additional_salary) not in (float, int):
            raise TypeError(f"the type of additional_salary {additional_salary} is not either float or int")
        if additional_salary <= 0:
            raise ValueError(f"the additional_salary {additional_salary} should be larger then 0")

        self.salary += additional_salary
        pass

    def update_skills(self, new_skills):
        if not isinstance(new_skills, list):
            raise TypeError(f"the new_skills {new_skills} is not of type list")
        if not all(skill != "" for skill in new_skills):
            raise ValueError(f"one of the values in new_skills {new_skills}, is not a Non-empty string")

        for skill in new_skills:
            if skill in self.skills:
                self.skills[skill] += 1
            else:
                self.skills[skill] = 1

    def update_availability(self, new_availability):
        if not isinstance(new_availability, tuple):
            raise TypeError(f"new_availability {new_availability}, is not of type tuple")
        if not all(type(availability) is int for availability in new_availability):
            raise TypeError(f"one or more of the availability values {new_availability} is not of type int")
        if not all(0 <= availability <= 23 for availability in new_availability):
            raise ValueError(f"one or more of the availability values {new_availability} is not between 0 to 23")
        if len(new_availability) != 2:
            raise ValueError(f"new_availability {new_availability} length is not 2")

        for availability_index in range(len(self.availability)):
            availability_start = self.availability[availability_index][0]
            availability_end = self.availability[availability_index][1]
            if availability_start <= new_availability[0] <= availability_end or availability_start <= new_availability[
                1] <= availability_end:
                self.availability[availability_index] = new_availability
                return
        self.availability.append(new_availability)

    def get_availability(self):
        return self.availability

    def get_skills(self):
        return self.skills

    def get_salary(self):
        return self.salary

    def get_worker_id(self):
        return self.worker_id

    def test_needed_skills(self, needed_skills):
        for key, skill_val in needed_skills.items():
            if key not in self.skills or (key in self.skills and skill_val > self.skills[key]):
                return False

        return True

    def test_time_frame(self, time):
        for time_frame in self.availability:
            if time_frame[1] > time[0] >= time_frame[0] or time_frame[1] >= time[1] > time_frame[0]:
                return True
        return False

    def upgrade_skills_by_1(self):
        for skill_key in self.skills:
            self.skills[skill_key] += 1
