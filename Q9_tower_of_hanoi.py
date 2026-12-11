# Q9. Tower of Hanoi
def hanoi(n, src, aux, dst):
    moves = []

    def solve(disks, source, auxiliary, destination):
        if disks == 0:
            return
        solve(disks - 1, source, destination, auxiliary)
        moves.append((source, destination))
        solve(disks - 1, auxiliary, source, destination)

    solve(n, src, aux, dst)
    return moves


if __name__ == "__main__":
    moves3 = hanoi(3, "A", "B", "C")
    print("Moves for n=3:", len(moves3))  # 7
    print("First three:", moves3[:3])

    moves4 = hanoi(4, "A", "B", "C")
    print("Moves for n=4:", len(moves4))  # 15

    print("Formula: 2**n - 1")
    print("Recurrence: T(n) = 2*T(n-1) + 1, with T(0) = 0")
