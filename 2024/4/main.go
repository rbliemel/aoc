package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"
	"strings"
)

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)

	fmt.Println(filename)
	// read the file
	file, err := os.Open(filename)
	defer file.Close()

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}

	// initialize 2-dim slices
	var sum1, sum2 int
	var board [][]string

	xmas := []string{"X", "M", "A", "S"}

	directions := [][]int{
		{0, 1},   // north
		{1, 0},   // east
		{0, -1},  // south
		{-1, 0},  // west
		{1, 1},   // northeast
		{1, -1},  // northwest
		{-1, 1},  // southeast
		{-1, -1}, // southwest
	}

	// Parse Input

	scanner := bufio.NewScanner(file)

	for scanner.Scan() {
		strings := strings.Split(scanner.Text(), "")
		board = append(board, strings)
	}

	// fmt.Println(board)
	for row := range board {
		for col, v := range board[row] {
			// Part1
			if v == "X" {
				for _, d := range directions {
					flag1 := true
					if inrange(row+3*d[0], 0, len(board)-1) && inrange(col+3*d[1], 0, len(board[row])-1) {
						for i := 1; i < 4; i++ {
							if (board[row+i*d[0]][col+i*d[1]]) != xmas[i] {
								flag1 = false
								break
							}
						}
						if flag1 {
							sum1 += 1
						}
					}
				}
			}
			// Part 2
			if v == "A" {
				var flag2, flag3 bool
				if inrange(row+1, 0, len(board)-1) && inrange(col+1, 0, len(board[row])-1) && inrange(row-1, 0, len(board)-1) && inrange(col-1, 0, len(board[row])-1) {
					//					if board[row+1][col+1] == board[row+1][col-1] == "M"
					if (board[row+1][col+1] == "M" && board[row-1][col-1] == "S") || (board[row+1][col+1] == "S" && board[row-1][col-1] == "M") {
						flag2 = true
					}
					if (board[row+1][col-1] == "M" && board[row-1][col+1] == "S") || (board[row+1][col-1] == "S" && board[row-1][col+1] == "M") {
						flag3 = true
					}
					if flag2 && flag3 {
						sum2 += 1
					}
				}

			}
		}
	}

	// Part1
	fmt.Println("Part1:", sum1)
	// Part2

	fmt.Println("Part2:", sum2)
}

func inrange(i int, j int, k int) bool {
	if i >= j && i <= k {
		return true
	}
	return false
}
