import methods
def dfs(order,start_board, xsize, ysize, solved_board, prev_boards, path = None, depth=0, maxdepth=20, prev_move=None, stats=None):
    if path is None:
        path = []
    if stats is None:
        stats = {'processed':0, 'max_recursion':0}
    stats['processed'] += 1
    if depth >= maxdepth:
        return None, path, stats['processed'], stats['max_recursion']

    for move in order:
        child = methods.move(move, start_board, xsize, ysize, prev_move)
        if child is None:
            continue
        if child == solved_board:
            path.append(move)
            if depth + 1 > stats['max_recursion']:
                stats['max_recursion'] = depth + 1
            return child, path, stats['processed'], stats['max_recursion']

        board_state = tuple(child)
        if board_state not in prev_boards or prev_boards[board_state] > depth + 1:
            prev_boards[board_state] = depth + 1
            path.append(move)
            result = dfs(order, child, xsize, ysize, solved_board, prev_boards, path, depth+1, maxdepth, move, stats)
            if result[0] is not None:
                return result
            path.pop()

    return None, path, stats['processed'], stats['max_recursion']


