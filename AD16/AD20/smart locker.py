class SmartLocker:
    def __init__(self, locker_id, owner_name,pin):
        self.locker_id = locker_id
        self.owner_name = owner_name
        self.__pin = pin
        self.__access_count = 0
    def verify_pin(self, entered_pin):
        return self.__pin == entered_pin
    def access_locker(self, entered_pin):
        if self.verify_pin(entered_pin):
            self.__access_count += 1
            return "access granted"
        else:
            return "access denied"
    def change_pin(self, old_pin, new_pin):
        if self.verify_pin(old_pin):
            self.__pin = new_pin
            return "PIN changed successfully"
        else:
            return "incorrect pin"
    def view_details(self):
        return f"locker ID: {self.locker_id},{self.__access_count}"
SmartLocker = SmartLocker("L101","ratna",1234)
print(SmartLocker.access_locker(1234))
print(SmartLocker.access_locker(1111))
print(SmartLocker.view_details())
print(SmartLocker.change_pin(1234, 5678))
print(SmartLocker.access_locker(5678))