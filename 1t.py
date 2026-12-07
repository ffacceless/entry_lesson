class ClockTime:
    def __init__(self, hours, minutes):
        if not self.is_valid(hours, minutes):
            raise ValueError("неправильное время")
        self.hours = hours
        self.minutes = minutes

    @staticmethod
    def is_valid(hours, minutes):
        if type(hours) is int and type(minutes) is int:
            return 0 <= hours <= 23 and 0 <= minutes <= 59
        return False

    def add_minutes(self, amount):
        if type(amount) is not int or amount < 0:
            raise ValueError("минуты должны быть положительным числом")

        t_minutes = self.hours * 60 + self.minutes + amount
        self.hours = (t_minutes // 60) % 24
        self.minutes = t_minutes % 60

    def to_string(self):
        h = str(self.hours)
        m = str(self.minutes)
        if self.hours < 10:
            h = "0" + h
        if self.minutes < 10:
            m = "0" + m
        return h + ":" + m

    def __str__(self):
        return self.to_string()


print(ClockTime.is_valid(23, 50))
print(ClockTime.is_valid(24, 0))
time = ClockTime(23, 50)
time.add_minutes(25)
print(time.to_string())