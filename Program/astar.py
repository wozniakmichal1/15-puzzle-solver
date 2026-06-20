import methods
import heapq

def astar(method, start_board, xsize, ysize, solved_board, prev_boards):
    if method == 'manh':
        return manh(start_board, xsize, ysize, solved_board, prev_boards)
    elif method == 'hamm':
        return hamm(start_board, xsize, ysize, solved_board, prev_boards)
    else:
        return None
    
def manh(start_board, xsize, ysize, solved_board, prev_boards):
    def get_heuristic(board):
        result = 0
        for i in range(len(board)):
            if board[i] == 0:
                continue

            proper_position = solved_board.index(board[i])
            proper_x = proper_position % xsize
            proper_y = proper_position // xsize

            cur_x = i % xsize
            cur_y = i // xsize

            result += abs(proper_x - cur_x) + abs(proper_y - cur_y)
        return result

    moves = ['R', 'D', 'U', 'L']
    processed = 0
    queue = []
    path = []
    depth = 0
    prev_move = None
    heuristic = get_heuristic(start_board)
    heapq.heappush(queue, (heuristic, start_board, depth, path, prev_move))
    while queue:
        total, curr_board, depth, path, prev_move = heapq.heappop(queue)
        processed += 1
        if curr_board == solved_board:
            return curr_board, path, processed

        for move in moves:
            child_board = methods.move(move, curr_board, xsize, ysize, prev_move)
            if child_board is None:
                continue

            child_tuple = tuple(child_board)
            if child_tuple not in prev_boards:
                prev_boards.add(child_tuple)
                new_path = path + [move]
                new_depth = depth + 1
                new_heuristic = get_heuristic(child_board)
                total_cost = new_depth + new_heuristic
                heapq.heappush(queue, (total_cost, child_board, new_depth, new_path, move))

    return None, path, processed

def hamm(start_board, xsize, ysize, solved_board, prev_boards):
    def get_wrong_positioned(board):
        count = 0
        for i in range(0, len(board)):
            if solved_board[i] != board[i] and board[i] != 0:
                count += 1
        return count
    moves = ['R','D','U','L']
    processed = 0
    queue = []
    path = []
    depth = 0
    counter = 0
    wrong_positioned = get_wrong_positioned(start_board)
    heapq.heappush(queue,(wrong_positioned, counter, depth, start_board, path, None))
    while queue:
        total_counter, c, depth, current_board, path, prev_move = heapq.heappop(queue)
        processed += 1
        if current_board == solved_board:
            return current_board, path, processed
        for move in moves:
            child = methods.move(move, current_board, xsize, ysize, prev_move)
            if child is None:
                continue
            child_tuple = tuple(child)
            if child_tuple not in prev_boards:
                prev_boards.add(child_tuple)
                new_path = path + [move]
                new_depth = depth + 1
                new_wrong_positioned = get_wrong_positioned(child)
                total = new_depth + new_wrong_positioned
                counter += 1
                heapq.heappush(queue, (total, counter, new_depth, child, new_path, move))
    return None, path, processed