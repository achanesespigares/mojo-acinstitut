# Dos hilos suman a la vez en el mismo contador. Cada uno apunta lo que lee y lo que escribe, y cuándo.
from max.algorithm import parallelize
from std.atomic import Atomic
from std.time import perf_counter_ns

comptime V = 3000

def main():
    var c = Atomic[Int64](0)
    var lee = List[Int](length=2 * V, fill=0)
    var t1 = List[Int](length=2 * V, fill=0)
    var t2 = List[Int](length=2 * V, fill=0)
    var listos = Atomic[Int64](0)
    def suma(k: Int) {mut c, mut lee, mut t1, mut t2, mut listos}:
        _ = listos.fetch_add(1)
        while listos.load() < 2: pass
        for i in range(V):
            var x = c.load()
            t1[k * V + i] = perf_counter_ns()
            lee[k * V + i] = Int(x)
            t2[k * V + i] = perf_counter_ns()
            c.store(x + 1)
    parallelize(suma, 2, 2)
    print(c.load())
    for i in range(2 * V): print(i // V, lee[i], t1[i], t2[i])
