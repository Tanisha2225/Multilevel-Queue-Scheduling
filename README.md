# Multilevel Queue Scheduling Simulator

**Subject:** Operating Systems  
**Project:** Multilevel Queue and Multilevel Feedback Queue Scheduling  
**Language:** Python 3

## How to run
1. Install Python 3.
2. Extract this ZIP file.
3. Open the project folder in VS Code.
4. Open `main.py`.
5. Run it using the Run button, or open Terminal and type:

```bash
python main.py
```

## Features
- Multilevel Queue (MLQ) scheduling.
- Multilevel Feedback Queue (MLFQ) scheduling.
- Process arrival time and burst time input.
- Gantt chart representation.
- Completion time, turnaround time and waiting time.
- Average turnaround time and average waiting time.

## Scheduling logic

### Multilevel Queue
Processes are permanently assigned to one of three queues:
- Queue 1 - System: FCFS
- Queue 2 - Interactive: Round Robin (time quantum = 2)
- Queue 3 - Batch: FCFS

Priority is Queue 1, then Queue 2, then Queue 3.

### Multilevel Feedback Queue
All processes enter Queue 0 first:
- Queue 0: Round Robin, quantum = 2
- Queue 1: Round Robin, quantum = 4
- Queue 2: FCFS

A process that does not finish within its time quantum moves to the next lower-priority queue.

## Sample input idea
Choose option 2 and enter 3 processes:
- P1: arrival 0, burst 5, queue type 1
- P2: arrival 1, burst 4, queue type 2
- P3: arrival 2, burst 6, queue type 3

For MLFQ, the queue type is collected for consistent input format but all processes start in Q0.

## Note
This is an educational simulator. It demonstrates queue selection and process demotion; it is not a real operating-system kernel scheduler.
