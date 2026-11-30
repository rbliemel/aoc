package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"

	"time"
)

type Coord struct {
	x, y int
}

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	var board = map[Coord]string{}

	var pos Coord
	var j, sum1 int
	var moves []Coord

	var breakflag bool
	flag.Parse()
	filename := flag.Arg(0)
	start := time.Now()
	//	fmt.Println(filename)
	// read the file
	file, err := os.Open(filename)

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}
	defer file.Close()

	// initialize 2 slices

	// Parse Input

	scanner := bufio.NewScanner(file)

	for scanner.Scan() {
		line := scanner.Text()
		if len(line) > 0 {
			if line[0] == '#' {
				// board
				for x, v := range line {
					pos.x = x
					pos.y = j
					board[pos] = string(v)

				}
				j++
			} else if line[0] != ' ' {
				for _, c := range line {
					var p Coord
					switch string(c) {
					case "^":
						p.x = 0
						p.y = -1
					case "v":
						p.x = 0
						p.y = 1
					case "<":
						p.x = -1
						p.y = 0
					case ">":
						p.x = 1
						p.y = 0
					}
					moves = append(moves, p)
				}
			}
		}
	}

	expboard := expand(board, j, j)

	// Part1

	//	fmt.Println(board)
	//	fmt.Println(moves)
	// find start
	r := findstart(board)

	for _, e := range moves {
		breakflag = false
		//	fmt.Println(e, checkmove(r, e, board))
		//	fmt.Println(e)
		//		if k == 3 {
		//			break
		//		}
		c := checkmove(r, e, board)
		//		fmt.Println(c)
		switch c {
		case 0:
			{
				board[r] = "."
				board[add(r, e)] = "@"
				r = add(r, e)
			}
		case 1:
			{

				for i := 1; i < j+1; i++ {
					var d Coord
					d.x = i * e.x
					d.y = i * e.y
					cc := checkmove(r, d, board)
					//					fmt.Println(c, cc)
					switch cc {
					case -1:
						{
							breakflag = true
						}
					case 0:
						{
							board[add(r, d)] = "O"
							board[r] = "."
							board[add(r, e)] = "@"
							r = add(r, e)
							breakflag = true
						}
					case 1:
						{
						}
					}
					if breakflag {
						break
					}
				}

			}
		}
		//		show(board, j, j)
	}

	show(board, j, j)

	for k, v := range board {
		if v == "O" {
			sum1 += 100*k.y + k.x
		}
	}

	fmt.Println("Part1:", sum1)
	part1 := time.Now()
	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")
	// Part2

	fmt.Println("Part2:")
	show(expboard, 2*j, 2*j)
	part2 := time.Now()
	fmt.Println(part2.UnixMilli()-start.UnixMilli(), "ms")
}

func findstart(board map[Coord]string) Coord {
	var pos Coord
	for k, v := range board {
		if v == "@" {
			return k
		}
	}
	return pos
}

func checkmove(r Coord, d Coord, board map[Coord]string) int {
	r.x = r.x + d.x
	r.y = r.y + d.y
	if board[r] == "#" {
		return -1
	}
	if board[r] == "." {
		return 0
	}
	if board[r] == "O" {
		return 1
	}
	return 0
}
func show(board map[Coord]string, lx int, ly int) {
	for j := range ly {
		for i := range lx {
			fmt.Print(board[Coord{i, j}])
		}
		fmt.Print("\n")
	}
}

func add(a Coord, b Coord) Coord {
	a.x = a.x + b.x
	a.y = a.y + b.y
	return a
}

func expand(board map[Coord]string, lx int, ly int) map[Coord]string {
	expandedboard := make(map[Coord]string)
	for j := range ly {
		for i := range lx {

			if board[Coord{i, j}] == "." {
				expandedboard[Coord{2 * i, j}] = "."
				expandedboard[Coord{2*i + 1, j}] = "."
			} else if board[Coord{i, j}] == "#" {
				expandedboard[Coord{2 * i, j}] = "#"
				expandedboard[Coord{2*i + 1, j}] = "#"
			} else if board[Coord{i, j}] == "O" {
				expandedboard[Coord{2 * i, j}] = "["
				expandedboard[Coord{2*i + 1, j}] = "]"
			} else if board[Coord{i, j}] == "@" {
				expandedboard[Coord{2 * i, j}] = "@"
				expandedboard[Coord{2*i + 1, j}] = "."

			}

		}
	}
	return expandedboard
}
