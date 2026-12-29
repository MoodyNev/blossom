from collections import deque
from time import sleep
N = 9
history = deque([0.0]* N, maxlen = N)
for x in range(10):
    history.appendleft(0.1 * x)
    print(history)
    sleep(1)