package main

import (
	"bufio"
	"flag"
	"fmt"
	"maps"
	"os"
	"time"
)

// Struct definitions
// Tuple -> to use as keys in a map

type Coord struct {
	x, y int
}

// Guard -> tuple of two tuples

type Guard struct {
	pos Coord
	dir Coord
}

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	var j, sum1, sum2 int
	var pos Coord
	var guard Guard
	var board = map[Coord]string{}
	var board2 = map[Coord]string{}
	var moves []Guard
	start := time.Now()
	dir := map[Coord]string{{0, -1}: "^",
		{1, 0}:  ">",
		{0, 1}:  "v",
		{-1, 0}: "<",
	}
	flag.Parse()
	filename := flag.Arg(0)

	//	fmt.Println(filename)
	// read the file
	file, err := os.Open(filename)
	defer file.Close()

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}

	// initialize 2 slices

	// Parse Input

	scanner := bufio.NewScanner(file)

	for scanner.Scan() {
		for i, v := range scanner.Text() {
			pos.x = i
			pos.y = j
			board[pos] = string(v)
			board2[pos] = string(v)
		}
		j += 1

	}

	// Part1
	// look for start
	for tile := range board {
		for d := range dir {
			if board[tile] == dir[d] {
				//				fmt.Println(tile, board[tile], d)
				guard = Guard{tile, d}
				moves = append(moves, guard)
			}
		}
	}

	// loop through board
	board, _ = loop(board, moves)

	for _, t := range board {
		if t == "X" {
			sum1 += 1
		}

	}

	fmt.Println("Part1:", sum1)
	part1 := time.Now()
	// show(board2, j, j)
	// Part2

	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")

	for k, t := range board {
		if t == "X" {
			board3 := maps.Clone(board2)
			board3[k] = "#"
			_, c := loop(board3, moves)
			if c > 10000 {
				sum2 += 1
			}
			//			fmt.Println(k, c)
			//			show(board2, j, j)

		}

	}
	fmt.Println("Part2:", sum2)
	part2 := time.Now()
	fmt.Println(part2.UnixMilli()-start.UnixMilli(), "ms")
}

func show(board map[Coord]string, lx int, ly int) {
	for j := range ly {
		for i := range lx {
			fmt.Print(board[Coord{i, j}])
		}
		fmt.Print("\n")
	}
}

func dequeue[T any](slice []T) (T, []T) {
	var t T
	if len(slice) == 0 {
		return t, slice
	}
	return slice[0], slice[1:]
}

func (g *Guard) nextpos() Coord {
	var c Coord
	c.x = g.pos.x + g.dir.x
	c.y = g.pos.y + g.dir.y
	return c
}

func (g *Guard) nextdir() Coord {
	var c Coord
	switch {
	case g.dir.x == 0 && g.dir.y == -1:
		c.x = 1
		c.y = 0
	case g.dir.x == 1 && g.dir.y == 0:
		c.x = 0
		c.y = 1
	case g.dir.x == 0 && g.dir.y == 1:
		c.x = -1
		c.y = 0
	case g.dir.x == -1 && g.dir.y == 0:
		c.x = 0
		c.y = -1
	}
	return c
}

func loop(board map[Coord]string, moves []Guard) (map[Coord]string, int) {
	var guard Guard
	var c int
	for {
		c += 1
		guard, moves = dequeue(moves)
		// end condition guard pos not on board maybe do this later in check
		//		if _, ok := board[guard.pos]; !ok {
		// put in end condition for a max loop
		if c > 10000 {
			return board, c
		}
		//	}

		// mark position as visited
		board[guard.pos] = "X"

		// check move and move or turn
		// if out of board -> break loop
		if board[guard.nextpos()] == "." || board[guard.nextpos()] == "X" {
			guard.pos = guard.nextpos()
			moves = append(moves, guard)
		} else if board[guard.nextpos()] == "#" {
			guard.dir = guard.nextdir()
			moves = append(moves, guard)
		} else {
			return board, c
		}

		//		fmt.Println(board[guard.pos])

	}

}
