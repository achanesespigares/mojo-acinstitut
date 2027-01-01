from max.gpu import global_idx
from max.gpu.host import DeviceContext
from std.sys import has_accelerator

comptime N = 14
comptime BLOCKS = 4
comptime PER_BLOCK = 4


def add(
    a: Pointer[Float32, MutAnyOrigin],
    b: Pointer[Float32, MutAnyOrigin],
    c: Pointer[Float32, MutAnyOrigin],
):
    var i = Int(global_idx.x)
    if i < N:
        c[unsafe_offset=i] = a[unsafe_offset=i] + b[unsafe_offset=i]


def main() raises:
    comptime if not has_accelerator():
        print("There's no GPU here")
    else:
        var gpu = DeviceContext()
        var a = gpu.enqueue_create_buffer[DType.float32](N)
        var b = gpu.enqueue_create_buffer[DType.float32](N)
        var c = gpu.enqueue_create_buffer[DType.float32](N)

        with a.map_to_host() as here_a, b.map_to_host() as here_b:
            for i in range(N):
                here_a[i] = Float32(i)
                here_b[i] = Float32(10 * i)

        gpu.enqueue_function[add](a, b, c, grid_dim=BLOCKS, block_dim=PER_BLOCK)
        gpu.synchronize()

        with c.map_to_host() as here_c:
            for i in range(N):
                print(here_c[i])
