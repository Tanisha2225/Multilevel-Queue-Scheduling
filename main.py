"""
MULTILEVEL QUEUE & MULTILEVEL FEEDBACK QUEUE SCHEDULING SIMULATOR
Operating Systems Project

Features:
1. Multilevel Queue (MLQ): processes stay in their assigned queue.
2. Multilevel Feedback Queue (MLFQ): processes begin in the top queue and
   move to lower-priority queues when they use their time quantum.
3. Gantt chart, completion time, turnaround time and waiting time.
"""

from collections import deque


def read_processes():
    processes = []
    print("\nEnter process details.")
    print("Queue types: 1 = System, 2 = Interactive, 3 = Batch")
    count = int(input("How many processes? "))

    for i in range(count):
        print(f"\nProcess P{i + 1}")
        arrival = int(input("Arrival time: "))
        burst = int(input("Burst time: "))
        while burst <= 0:
            print("Burst time must be greater than 0.")
            burst = int(input("Burst time: "))
        qtype = int(input("Queue type (1/2/3): "))
        while qtype not in (1, 2, 3):
            qtype = int(input("Please enter 1, 2, or 3: "))

        processes.append({
            "pid": f"P{i + 1}",
            "arrival": arrival,
            "burst": burst,
            "remaining": burst,
            "qtype": qtype,
            "completion": 0,
            "first_start": None,
        })
    return processes


def add_segment(chart, pid, start, end):
    if end > start:
        chart.append((pid, start, end))


def print_results(processes, chart, title):
    print("\n" + "=" * 68)
    print(title)
    print("=" * 68)
    print("\nGantt Chart:")
    if chart:
        print(" | ".join(f"{pid} [{start}-{end}]" for pid, start, end in chart))
    else:
        print("No execution.")

    print("\nProcess  Arrival  Burst  Completion  Turnaround  Waiting")
    total_tat = total_wt = 0
    for p in sorted(processes, key=lambda x: int(x["pid"][1:])):
        tat = p["completion"] - p["arrival"]
        wt = tat - p["burst"]
        total_tat += tat
        total_wt += wt
        print(f'{p["pid"]:<8} {p["arrival"]:<8} {p["burst"]:<6} '
              f'{p["completion"]:<11} {tat:<11} {wt}')
    n = len(processes)
    if n:
        print(f"\nAverage Turnaround Time: {total_tat / n:.2f}")
        print(f"Average Waiting Time:    {total_wt / n:.2f}")


def multilevel_queue(processes):
    """Fixed queues: System=FCFS, Interactive=Round Robin, Batch=FCFS.
       Queue priority: System > Interactive > Batch.
    """
    qs = {1: deque(), 2: deque(), 3: deque()}
    pending = sorted(processes, key=lambda p: p["arrival"])
    time = 0
    chart = []
    completed = 0
    quantum = 2

    while completed < len(processes):
        # Admit all processes that have arrived.
        while pending and pending[0]["arrival"] <= time:
            p = pending.pop(0)
            qs[p["qtype"]].append(p)

        # If no process is ready, move time to the next arrival.
        if not any(qs.values()):
            if pending:
                time = max(time, pending[0]["arrival"])
                continue
            break

        # Strict priority between queues.
        qid = next(q for q in (1, 2, 3) if qs[q])
        p = qs[qid].popleft()

        if p["first_start"] is None:
            p["first_start"] = time

        if qid == 2:  # Interactive queue uses Round Robin.
            run = min(quantum, p["remaining"])
        else:         # System and Batch queues use FCFS.
            run = p["remaining"]

        start = time
        time += run
        p["remaining"] -= run
        add_segment(chart, p["pid"], start, time)

        # Admit arrivals during the execution interval.
        while pending and pending[0]["arrival"] <= time:
            new_p = pending.pop(0)
            qs[new_p["qtype"]].append(new_p)

        if p["remaining"] == 0:
            p["completion"] = time
            completed += 1
        else:
            qs[qid].append(p)

    print_results(processes, chart, "MULTILEVEL QUEUE (MLQ) SCHEDULING")


def multilevel_feedback_queue(processes):
    """MLFQ: all jobs start in Q0.
       Q0: Round Robin, quantum 2
       Q1: Round Robin, quantum 4
       Q2: FCFS
       A process using its full quantum is demoted.
    """
    q0, q1, q2 = deque(), deque(), deque()
    pending = sorted(processes, key=lambda p: p["arrival"])
    time = 0
    chart = []
    completed = 0
    for p in processes:
        p["remaining"] = p["burst"]
        p["completion"] = 0
        p["first_start"] = None
        p["level"] = 0

    while completed < len(processes):
        while pending and pending[0]["arrival"] <= time:
            p = pending.pop(0)
            p["level"] = 0
            q0.append(p)

        if not (q0 or q1 or q2):
            if pending:
                time = max(time, pending[0]["arrival"])
                continue
            break

        if q0:
            p, level, quantum = q0.popleft(), 0, 2
        elif q1:
            p, level, quantum = q1.popleft(), 1, 4
        else:
            p, level, quantum = q2.popleft(), 2, None

        if p["first_start"] is None:
            p["first_start"] = time

        run = p["remaining"] if quantum is None else min(quantum, p["remaining"])
        start = time
        time += run
        p["remaining"] -= run
        add_segment(chart, p["pid"] + f"(Q{level})", start, time)

        # Newly arrived jobs enter the highest-priority queue.
        while pending and pending[0]["arrival"] <= time:
            new_p = pending.pop(0)
            new_p["level"] = 0
            q0.append(new_p)

        if p["remaining"] == 0:
            p["completion"] = time
            completed += 1
        elif level == 0:
            p["level"] = 1
            q1.append(p)
        elif level == 1:
            p["level"] = 2
            q2.append(p)
        else:
            q2.append(p)

    print_results(processes, chart, "MULTILEVEL FEEDBACK QUEUE (MLFQ) SCHEDULING")


def main():
    print("=" * 68)
    print("       MULTILEVEL QUEUE SCHEDULING SIMULATOR")
    print("                 OPERATING SYSTEMS PROJECT")
    print("=" * 68)
    while True:
        print("\nMAIN MENU")
        print("1. Multilevel Queue Scheduling (MLQ)")
        print("2. Multilevel Feedback Queue Scheduling (MLFQ)")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            data = read_processes()
            multilevel_queue(data)
        elif choice == "2":
            data = read_processes()
            multilevel_feedback_queue(data)
        elif choice == "3":
            print("\nThank you for using the simulator!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
