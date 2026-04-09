class Timer:
    def __init__(self,hrs=0,min=0,sec=0):
        # Write code here
        self.hrs = hrs
        self.min = min
        self.sec = sec

    def __str__(self):
        # Write code here
        return format_time(self.hrs,self.min,self.sec) #f"{self.hrs}:{self.min}:{self.sec}"

    def next_second(self):
        # Write code here
        self.sec += 1
        if self.sec == 60:
            self.min += 1
            self.sec = 0
            if self.min == 60:
                self.hrs += 1
                self.min = 0
                if self.hrs == 24:
                    self.hrs = 0

    def prev_second(self):
        # Write code here
        self.sec -=1
        if self.sec < 0:
            self.min -=1
            self.sec = 59
            if self.min < 0:
                self.hrs -= 1
                self.min = 59
                if self.hrs < 0:
                    self.hrs = 23
                    
    
                
def format_time(h,m,s):
    return (f"{h:02d}:{m:02d}:{s:02d}")

timer = Timer(23, 59, 59)
print(timer)
timer.next_second()
print(timer)
timer.prev_second()
print(timer)