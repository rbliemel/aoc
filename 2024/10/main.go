package main

import (
	"bufio"
	"errors"
	"flag"
	"fmt"
	"os"
	"strconv"
	"time"
)

type Coord struct {
	x, y int
}

// implement Set with add and size, clear (need not more)

type set struct {
	elements map[Coord]struct{}
}

func NewSet() *set {
	return &set{elements: make(map[Coord]struct{})}
}

func (s *set) Add(value Coord) {
	s.elements[value] = struct{}{}
}

func (s *set) Size() int {
	return len(s.elements)
}

// Implement Stack

type stack struct {
	s []Coord
}

func NewStack() *stack {
	return &stack{make([]Coord, 0)}
}

func (s *stack) Push(v Coord) {
	s.s = append(s.s, v)
}

func (s *stack) Pop() (Coord, error) {
	var res Coord
	l := len(s.s)
	if l == 0 {
		return res, errors.New("Empty Stack")
	}

	res = s.s[l-1]
	s.s = s.s[:l-1]
	return res, nil
}

// end implement stack

func main() {
	var board = map[Coord]int{}
	var pos Coord
	var j, sum, sum2 int
	dir := []Coord{
		{0, 1},  // east
		{1, 0},  // south
		{-1, 0}, // west
		{0, -1}, // north
	}
	var th []Coord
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

	scanner := bufio.NewScanner(file)

	for scanner.Scan() {
		for i, v := range scanner.Text() {
			pos.x = i
			pos.y = j
			board[pos], _ = strconv.Atoi(string(v))

		}
		j += 1

	}
	//	fmt.Println(dir)
	// Part1
	//s := NewStack()
	for k, v := range board {
		if int(v) == 0 {
			th = append(th, k)
		}
	}

	for _, t := range th {
		res := NewSet()
		s := NewStack()
		s.Push(t)
		for {
			k, err := s.Pop()
			if err != nil {
				//			fmt.Println(err)
				break
			}

			for _, d := range dir {
				if valid(k, d, j) {
					if board[add(k, d)] == board[k]+1 {
						//					fmt.Println(board[add(k, d)])
						if board[add(k, d)] == 9 {
							res.Add(add(k, d))
							sum2++
						} else {
							s.Push(add(k, d))
						}
					}
				}

			}
		}
		//	fmt.Println(i, t, res.Size(), res)
		sum += res.Size()
	}

	fmt.Println("Part1:", sum)
	part1 := time.Now()
	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")
	// Part2

	fmt.Println("Part2:", sum2)
	part2 := time.Now()
	fmt.Println(part2.UnixMilli()-start.UnixMilli(), "ms")
}

func valid(c Coord, d Coord, j int) bool {
	if c.x+d.x >= 0 && c.x+d.x <= j && c.y+d.y >= 0 && c.y+d.y <= j {
		return true
	}
	return false
}

func add(c Coord, d Coord) Coord {
	var v Coord
	v.x = c.x + d.x
	v.y = c.y + d.y
	return v
}
