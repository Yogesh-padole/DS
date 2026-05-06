                                                                                  Assignment no 3

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

numbers = [1, 2, 3, 4, 5, 6]

chunk_size = len(numbers) // size
start = rank * chunk_size
end = start + chunk_size

local_numbers = numbers[start:end]
local_sum = sum(local_numbers)

print(f"Local sum at rank {rank}: {local_sum}")

total_sum = comm.reduce(local_sum, op=MPI.SUM, root=0)

if rank == 0:
    print(f"Global sum: {total_sum}")