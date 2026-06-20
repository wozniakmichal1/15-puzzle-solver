from collections import deque
import methods
def bfs(order, start_board, xsize, ysize, solved_board, prev_boards):
    processed = 0
    queue = deque([(start_board, [])])
    while queue:
        board, path = queue.popleft()
        processed += 1
        if board == solved_board:
            return board, path, processed
        for move in order:
            child = methods.move(move, board, xsize, ysize, path[-1] if path else None)
            if child and tuple(child) not in prev_boards:
                prev_boards.add(tuple(child))
                queue.append((child, path + [move]))
    return None, path, processed