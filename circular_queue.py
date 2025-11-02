class Queue:
  def __init__(self, capacity):
    self.capacity = capacity
    self.storage = [None] * capacity
    self.front = 0
    self.rear = 0
    self.size = 0
    
  def is_full(self):
    return self.size == self.capacity
  
  def enqueue(self, data):
    if (self.is_full()):
      raise Exception("Queue is full")
    self.storage[self.rear] = data
    self.rear = (self.rear + 1) % self.capacity
    self.size += 1
    
  def dequeue(self):
    if (self.size == 0):
      return None
    data = self.storage[self.front]
    self.front = (self.front + 1) % self.capacity
    self.size -= 1
    return data
  