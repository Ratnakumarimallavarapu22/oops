class employee:
    def __init__(self, emp_id, name, skills):
        self.emp_id = emp_id
        self.name = name
        self.skills = list(set(skills))
n = int(input())
employee = []
all_skills = set()

        