import random
import time
import threading
import queue
from collections import deque


data_queue = queue.Queue()

last_values = deque(maxlen=10)

total_values = 0
warning_count = 0
overall_sum = 0

running = True


def encode(value):

    high = value >> 8
    low = value & 0xFF

    return high, low


def decode(high, low):

    value = (high << 8) | low

    return value


# sensor thread
def sensor():

    while running:

        value = random.randint(0, 4095)

        high, low = encode(value)

        data_queue.put((high, low))

        time.sleep(0.1)


# monitor thread
def monitor():

    global total_values
    global warning_count
    global overall_sum

    while running or not data_queue.empty():

        try:

            high, low = data_queue.get(timeout=1)

            value = decode(high, low)

            last_values.append(value)

            total_values += 1

            overall_sum += value

            running_avg = sum(last_values) / len(last_values)

            print("Received:", value,
                  "| Running Avg:", round(running_avg, 2))

            if running_avg > 3000:

                print("WARNING: Running avg =", round(running_avg, 2),
                      "- too high!")

                warning_count += 1

            elif running_avg < 500:

                print("WARNING: Running avg =", round(running_avg, 2),
                      "- too low!")

                warning_count += 1

        except queue.Empty:
            pass


sensor_thread = threading.Thread(target=sensor)

monitor_thread = threading.Thread(target=monitor)

sensor_thread.start()

monitor_thread.start()


time.sleep(20)

running = False


sensor_thread.join()

monitor_thread.join()


print("\nTotal values received:", total_values)

if total_values > 0:

    overall_avg = overall_sum / total_values

    print("Overall average:", round(overall_avg, 2))

print("Threshold warnings:", warning_count)