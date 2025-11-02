from collections import deque
from functools import reduce

class Process():
  def __init__(self, name: str, arrival_time: int, execution_time: int):
    self.name = name
    self.arrival_time = arrival_time
    self.execution_time = execution_time
    self.reaming_execution_time = execution_time
    self.finished_at = None
    
  def execute_process(self, quantum: int, current_time: int):
    if self.reaming_execution_time > quantum:
      self.reaming_execution_time -= quantum
      return current_time + quantum
    current_time += self.reaming_execution_time
    self.reaming_execution_time = 0
    self.finished_at = current_time
    return current_time
    

class RoundRobin():
  def __init__(self, processes: list[Process], quantum: int):
    self.remaining_processes = list(processes)
    self.finished_processes = []
    self.quantum = quantum
    self.current_time = 0

  def start(self):
    while len(self.remaining_processes):
      for process in list(self.remaining_processes):
        current_process = process
        
        if self.quantum <= current_process.reaming_execution_time:
          self.current_time += self.quantum
          current_process.execute_process(self.quantum, self.current_time)
        else:
          self.current_time += current_process.reaming_execution_time
          current_process.execute_process(current_process.reaming_execution_time, self.current_time)
        if current_process.reaming_execution_time == 0:
          self.finished_processes.append(current_process)
          self.remaining_processes.remove(current_process)

  def calculate_turnaround(self):
    if self.remaining_processes:
      raise Exception("Processes aren't finished")
    processes_quantity = len(self.finished_processes)
    sum_executed_time = reduce(lambda x, y: x + y, (
      (process.finished_at - process.arrival_time)  for process in self.finished_processes
    ), 0)
    if not processes_quantity:
      raise Exception("Invalid data while trying calculate turnaround")
    return sum_executed_time / processes_quantity
      
