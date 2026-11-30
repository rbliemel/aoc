package main

import (
	"bufio"
	"flag"
	"fmt"
	"iter"
	"os"
	"time"
)

type Coord struct {
	x, y int
}

// define generic HashSet
type HashSet[T comparable] struct {
	m map[T]struct{}
}

// New creates a new HashSet.
func New[T comparable]() *HashSet[T] {
	return &HashSet[T]{m: make(map[T]struct{})}
}

// define Add -> add an element
func (hs *HashSet[T]) Add(val T) {
	hs.m[val] = struct{}{}
}

// define All -> iterate through hashset
func (hs *HashSet[T]) All() iter.Seq[T] {
	return func(yield func(T) bool) {
		for v := range hs.m {
			if !yield(v) {
				return
			}
		}
	}
}

func main() {
	var board = map[Coord]string{}
	var loc1 = map[Coord]string{}
	var loc2 = map[Coord]string{}
	a_type := New[rune]()
	var p []Coord
	var pos Coord
	var j, sum1, sum2 int
	//	var antinodes = map[Coord]string{}
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)
	start := time.Now()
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
			loc1[pos] = "."
			loc2[pos] = "."
			if string(v) != "." {
				a_type.Add(v)
			}
		}
		j++
	}

	// Part1

	// show(board, j, j)

	for e := range a_type.All() {
		p = nil
		//		fmt.Println(string(k))
		for k, val := range board {
			if val == string(e) {

				//				fmt.Println(string(e), k)
				p = append(p, k)
			}

		}
		for _, pair := range permutate(p) {
			//			fmt.Println(pair, antinode(pair[0], pair[1], j))
			for _, a := range antinode(pair[0], pair[1], j, 1) {
				loc1[a] = "#"
			}
			for _, t := range antinode(pair[0], pair[1], j, 2) {
				loc2[t] = "#"
			}

		}

	}

	//	show(loc1, j, j)
	show(loc2, j, j)

	for _, v := range loc1 {
		if v == "#" {
			sum1++
		}

	}

	for _, v := range loc2 {
		if v == "#" {
			sum2++
		}

	}

	fmt.Println("Part1:", sum1)
	part1 := time.Now()
	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")
	// Part2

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

// helper function to permutate elements into pairs
func permutate(slice []Coord) [][]Coord {
	var result [][]Coord
	var pair []Coord
	for i := range slice {
		if i < len(slice) {
			for j := i + 1; j < len(slice); j++ {
				pair = append(pair, slice[i], slice[j])
				result = append(result, pair)
				pair = nil
			}

		}

	}
	return result
}

// compute the positions of the antidotes
func antinode(c1 Coord, c2 Coord, dim int, part int) []Coord {
	var slice []Coord
	var d, d1, d2 Coord
	d.x = c2.x - c1.x
	d.y = c2.y - c1.y
	if part == 1 {
		d1.x = c1.x - d.x
		d1.y = c1.y - d.y
		d2.x = c2.x + d.x
		d2.y = c2.y + d.y
		// check bounds
		if d1.x >= 0 && d1.x < dim && d1.y >= 0 && d1.y < dim {
			slice = append(slice, d1)
		}
		if d2.x >= 0 && d2.x < dim && d2.y >= 0 && d2.y < dim {
			slice = append(slice, d2)
		}

		return slice
	} else {
		slice = append(slice, c1, c2)
		// iterate over multiplier of  the distance
		for m := 1; m < dim; m++ {
			d1.x = c1.x - m*d.x
			d1.y = c1.y - m*d.y
			d2.x = c2.x + m*d.x
			d2.y = c2.y + m*d.y

			if d1.x >= 0 && d1.x < dim && d1.y >= 0 && d1.y < dim {
				slice = append(slice, d1)
			}
			if d2.x >= 0 && d2.x < dim && d2.y >= 0 && d2.y < dim {
				slice = append(slice, d2)
			}

		}
		return slice
	}
}
