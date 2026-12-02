# Sample answers (generated with exam-mode)

Prompt: *"Java, Unit III. 10 marks: Explain the life cycle of a thread with a neat diagram."*

---

## Q. Explain the life cycle of a thread in Java with a neat diagram. *(10 Marks)*

### 1. Introduction
A **thread** is the smallest unit of execution within a process. In Java, threads are created by **extending the `Thread` class** or **implementing the `Runnable` interface**. During its lifetime, a thread moves through several **states**, controlled by the **JVM thread scheduler** and by methods such as `start()`, `sleep()`, `wait()`, `notify()` and `join()`.

### 2. Diagram

```
                start()
   +-------+  --------->  +-----------+   scheduler picks   +-----------+
   |  NEW  |              | RUNNABLE  | ------------------> |  RUNNING  |
   +-------+              +-----------+ <------------------ +-----+-----+
                                ^          yield() / time         |
                                |          slice over             |
                                |                                 | sleep(), wait(),
                                |  notify(), sleep time over,     | join(), I/O, lock
                                |  I/O done, lock acquired        v
                                |                         +----------------+
                                +------------------------ | BLOCKED /      |
                                                          | WAITING        |
                                                          +----------------+
                                       run() completes            |
                     +--------------+ <---------------------------+ (from RUNNING)
                     |  TERMINATED  |
                     |   (Dead)     |
                     +--------------+
              Fig. 1: Life cycle of a thread in Java
```

**How to draw it:** five boxes — New, Runnable, Running, Blocked/Waiting, Terminated. Arrow New → Runnable (`start()`), Runnable ⇄ Running (scheduler / `yield()`), Running → Blocked (`sleep()`, `wait()`, I/O), Blocked → Runnable (`notify()`, time over), Running → Terminated (`run()` ends). Caption below.

### 3. States of a thread

1. **New** — The thread object is created using `new Thread()` but `start()` has not been called. It is not yet alive.
2. **Runnable** — After `start()`, the thread is ready to run and waits in the queue for CPU time from the scheduler.
3. **Running** — The scheduler has selected the thread and its `run()` method is executing.
4. **Blocked / Waiting** — The thread is alive but temporarily not eligible to run: it called `sleep()`, `wait()` or `join()`, is waiting for I/O, or is waiting to acquire a lock (`synchronized`). It returns to Runnable when the condition is over.
5. **Terminated (Dead)** — The `run()` method has finished or an uncaught exception occurred. A dead thread cannot be restarted.

> Note: Java's `Thread.State` enum names these `NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED` — "Running" is part of `RUNNABLE` in the API. Mention this for full marks.

### 4. Example program

```java
class MyThread extends Thread {
    public void run() {                       // RUNNING
        try {
            System.out.println("Thread running");
            Thread.sleep(500);                // TIMED_WAITING
        } catch (InterruptedException e) {
            System.out.println(e);
        }
        System.out.println("Thread finished"); // then TERMINATED
    }
}

public class LifeCycleDemo {
    public static void main(String[] args) throws InterruptedException {
        MyThread t = new MyThread();
        System.out.println(t.getState());     // NEW
        t.start();
        System.out.println(t.getState());     // RUNNABLE
        t.join();                             // main waits for t
        System.out.println(t.getState());     // TERMINATED
    }
}
```

**Output:**
```
NEW
RUNNABLE
Thread running
Thread finished
TERMINATED
```
*(The order of the second and third lines can vary, because thread scheduling is not fixed.)*

### 5. Important methods

| Method | Effect on state |
|---|---|
| `start()` | New → Runnable |
| `sleep(ms)` | Running → Timed waiting |
| `wait()` / `notify()` | Running → Waiting / Waiting → Runnable |
| `join()` | Caller waits until the other thread terminates |
| `yield()` | Running → Runnable (hint to the scheduler) |

### 6. Conclusion
A thread passes through **New → Runnable → Running → (Blocked/Waiting) → Terminated**. Understanding these states helps in writing correct multithreaded programs and avoiding problems like deadlock and starvation.

*Memory hook (don't write in exam): **N**ew **R**ecruits **R**un, **W**ait, **T**erminate.*

---

## 2-mark version

> **Q. What is a thread?**
> A **thread** is a **lightweight sub-process**, the smallest unit of execution, that runs **concurrently** with other threads and **shares the memory** of its process. In Java it is created by extending `Thread` or implementing `Runnable`.
