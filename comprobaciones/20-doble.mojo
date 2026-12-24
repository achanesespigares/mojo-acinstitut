# El núcleo del ejercicio 3 del capítulo 20: solo se compila.
from max.gpu import global_idx
from max.gpu.host import DeviceContext
from std.sys import has_accelerator

comptime N = 14

def doble(a: Pointer[Float32, MutAnyOrigin], c: Pointer[Float32, MutAnyOrigin]):
    var i = Int(global_idx.x)
    if i < N:
        c[unsafe_offset=i] = a[unsafe_offset=i] * 2

def main() raises:
    comptime if has_accelerator():
        var gpu = DeviceContext()
        var a = gpu.enqueue_create_buffer[DType.float32](N)
        var c = gpu.enqueue_create_buffer[DType.float32](N)
        gpu.enqueue_function[doble](a, c, grid_dim=4, block_dim=4)
        gpu.synchronize()
