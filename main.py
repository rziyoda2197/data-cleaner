import time
import psutil
import os

class PerformanceBenchmarkTool:
    def __init__(self):
        self.process = psutil.Process(os.getpid())

    def get_cpu_usage(self):
        return self.process.cpu_percent(interval=1)

    def get_memory_usage(self):
        return self.process.memory_percent()

    def get_disk_usage(self):
        return psutil.disk_usage('/').percent

    def get_network_usage(self):
        return psutil.net_io_counters().bytes_sent + psutil.net_io_counters().bytes_recv

    def run_benchmark(self, iterations):
        cpu_usage = []
        memory_usage = []
        disk_usage = []
        network_usage = []

        for _ in range(iterations):
            cpu_usage.append(self.get_cpu_usage())
            memory_usage.append(self.get_memory_usage())
            disk_usage.append(self.get_disk_usage())
            network_usage.append(self.get_network_usage())

        return {
            'cpu_usage': cpu_usage,
            'memory_usage': memory_usage,
            'disk_usage': disk_usage,
            'network_usage': network_usage
        }

    def run_memory_intensive_task(self, iterations):
        data = [i for i in range(iterations)]

        for _ in range(iterations):
            del data[:]

    def run_cpu_intensive_task(self, iterations):
        for _ in range(iterations):
            for i in range(10000000):
                pass

    def run_disk_intensive_task(self, iterations):
        with open('test.txt', 'w') as f:
            for _ in range(iterations):
                f.write('Hello, World!')

    def run_network_intensive_task(self, iterations):
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(('www.google.com', 80))
        for _ in range(iterations):
            s.send(b'Hello, World!')

if __name__ == '__main__':
    tool = PerformanceBenchmarkTool()
    iterations = 10

    print('CPU usage:', tool.get_cpu_usage())
    print('Memory usage:', tool.get_memory_usage())
    print('Disk usage:', tool.get_disk_usage())
    print('Network usage:', tool.get_network_usage())

    print('Running CPU-intensive task...')
    start_time = time.time()
    tool.run_cpu_intensive_task(iterations)
    end_time = time.time()
    print('CPU usage:', tool.get_cpu_usage())
    print('Time taken:', end_time - start_time)

    print('Running memory-intensive task...')
    start_time = time.time()
    tool.run_memory_intensive_task(iterations)
    end_time = time.time()
    print('Memory usage:', tool.get_memory_usage())
    print('Time taken:', end_time - start_time)

    print('Running disk-intensive task...')
    start_time = time.time()
    tool.run_disk_intensive_task(iterations)
    end_time = time.time()
    print('Disk usage:', tool.get_disk_usage())
    print('Time taken:', end_time - start_time)

    print('Running network-intensive task...')
    start_time = time.time()
    tool.run_network_intensive_task(iterations)
    end_time = time.time()
    print('Network usage:', tool.get_network_usage())
    print('Time taken:', end_time - start_time)
