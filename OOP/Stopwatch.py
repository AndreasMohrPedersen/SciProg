from time import time
from time import sleep
class stopwatch:
    def __init__(self, start=None, stop=None, lap_time=None, lap_times=[]):
        self.start_time = start
        self.stop_time = stop
        self.lap_time = lap_time
        self.laptimes = lap_times
     
    def start(self):
        self.start_time = time()
        
    def stop(self):
        self.stop_time = time()
    
    def lap(self):
        self.lap_time = time()-self.start_time
        self.laptimes.append(self.lap_time)
        
    def lap_times(self):
        return self.laptimes + [time()-self.start_time]
    
    def total_times(self):
        return self.stop_time-self.start_time
    
    def __str__(self):
        return "\n".join([f"lap {i+1}: {j:.2f}" for i,j in enumerate(self.lap_times())])
    
watch = stopwatch()
watch.start()
sleep(1)
watch.lap()
sleep(1)
watch.lap()
sleep(1)
watch.lap()
sleep(1)
watch.lap()
sleep(1)
watch.stop()
print(watch.total_times())
print(watch)