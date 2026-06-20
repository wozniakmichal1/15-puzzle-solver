import argparse
import astar
import bfs
import dfs
import time

def args(args_parse):
    search_type = args_parse.algorithm.lower()
    stats_file = args_parse.output
    solved_file = args_parse.solution
    ORDER = []
    xsize = 0
    ysize = 0
    input_board = []

    if search_type == 'astr':
        ORDER.append(args_parse.order)
    else:
        for element in args_parse.order:
            ORDER.append(element)

    with open(args_parse.source, 'r') as source:
        first_line = True
        for line in source:
            if first_line:
                first_line = False
                line = line.strip().split()
                xsize = int(line[0])
                ysize = int(line[1])
                continue
            line = line.strip().split()
            for element in line:
                input_board.append(int(element))
    return ORDER, xsize, ysize, search_type, stats_file, input_board, solved_file

def create_solved_board(size):
    solved_board = []
    for i in range(1, size):
        solved_board.append(i)
    solved_board.append(0)
    return solved_board


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Algorithm, order, source file, solution file, "
                                                 "stat output file")
    parser.add_argument('algorithm')
    parser.add_argument('order')
    parser.add_argument('source')
    parser.add_argument('solution')
    parser.add_argument('output')
    args_parse = parser.parse_args()
    ORDER, xsize, ysize, search_type, stats_file, input_board, solved_file = args(args_parse)
    solved_board = create_solved_board(xsize * ysize)
    prev_boards = set()
    processed = 0

    prev_boards.add(tuple(input_board))
    calculation_time_start = time.perf_counter()
    if search_type == 'bfs':
        result_board, path, processed = bfs.bfs(ORDER, input_board, xsize, ysize, solved_board, prev_boards)
        max_recursion = len(path)
    elif search_type == 'dfs':
        prev_boards = dict()
        prev_boards[tuple(input_board)] = 0
        result_board, path, processed, max_recursion  = dfs.dfs(ORDER, input_board, xsize, ysize, solved_board, prev_boards)
    elif search_type == 'astr':
        result_board, path, processed = astar.astar(ORDER[0], input_board, xsize, ysize, solved_board, prev_boards)
        max_recursion = len(path)
    else:
        print('Invalid search type')
    calculation_time_end = time.perf_counter()
    calculated_duration = round((calculation_time_end - calculation_time_start) * 1000, 3)


    with open(solved_file, 'w', encoding='utf-8') as out:
        if result_board is None:
            out.write("-1\n")
        else:
            out.write(f"{len(path)}\n")
            out.write(f"{" ".join(path)}")
    with open(stats_file,'w', encoding='utf-8') as stats:
        if result_board is None:
            stats.write("-1\n")
        else:
            stats.write(f"{len(path)}\n")

        stats.write(f"{len(prev_boards)}\n")
        stats.write(f"{processed}\n")
        stats.write(f"{max_recursion}\n")
        stats.write(f"{calculated_duration}\n")