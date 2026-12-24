from max.gpu import global_idx
from max.gpu.host import DeviceContext
from std.sys import has_accelerator

comptime N = 14
comptime BLOQUES = 4
comptime POR_BLOQUE = 4


def suma(
    a: Pointer[Float32, MutAnyOrigin],
    b: Pointer[Float32, MutAnyOrigin],
    c: Pointer[Float32, MutAnyOrigin],
):
    var i = Int(global_idx.x)
    if i < N:
        c[unsafe_offset=i] = a[unsafe_offset=i] + b[unsafe_offset=i]


def main() raises:
    comptime if not has_accelerator():
        print("Aquí no hay GPU")
    else:
        var gpu = DeviceContext()
        var a = gpu.enqueue_create_buffer[DType.float32](N)
        var b = gpu.enqueue_create_buffer[DType.float32](N)
        var c = gpu.enqueue_create_buffer[DType.float32](N)

        with a.map_to_host() as aqui_a, b.map_to_host() as aqui_b:
            for i in range(N):
                aqui_a[i] = Float32(i)
                aqui_b[i] = Float32(10 * i)

        gpu.enqueue_function[suma](a, b, c, grid_dim=BLOQUES, block_dim=POR_BLOQUE)
        gpu.synchronize()

        with c.map_to_host() as aqui_c:
            for i in range(N):
                print(aqui_c[i])
