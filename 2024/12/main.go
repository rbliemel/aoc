package main

import (
	"bufio"
	"errors"
	"flag"
	"fmt"
	"os"
	"time"
)

type Coord struct {
	x, y int
}

type stack struct {
	s []Coord
}

type region struct {
	val    string
	area   int
	pos    set
	corner int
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

// implement Set with add and isin, clear (need not more)

type set struct {
	elements map[Coord]struct{}
}

func NewSet() *set {
	return &set{elements: make(map[Coord]struct{})}
}

func (s *set) Add(value Coord) {
	s.elements[value] = struct{}{}
}

func (s *set) Contains(value Coord) bool {
	_, found := s.elements[value]
	return found
}

func (s *set) Size() int {
	return len(s.elements)
}

func (s *set) List() []Coord {
	keys := make([]Coord, 0, len(s.elements))
	for key := range s.elements {
		keys = append(keys, key)
	}
	return keys
}

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)
	start := time.Now()
	var pos Coord
	var board = map[Coord]string{}
	var i, j, sum1, sum2 int
	var regions = map[int]region{}

	dir := []Coord{
		{0, -1},  // north
		{1, -1},  // northeast
		{1, 0},   // east
		{1, 1},   // southeast
		{0, 1},   // south
		{-1, 1},  // southwest
		{-1, 0},  // west
		{-1, -1}, // northwest
	}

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
	scanner.Split(bufio.ScanWords)
	for scanner.Scan() {
		for i, v := range scanner.Text() {
			pos.x = i + 1
			pos.y = j + 1
			board[pos] = string(v)

		}
		j += 1
	}
	for i := 0; i <= j+2; i++ {
		pos.x = i
		pos.y = 0
		board[pos] = "0"
		pos.y = j + 2
		board[pos] = "0"
		pos.x = 0
		pos.y = i
		board[pos] = "0"
		pos.x = j + 2
		board[pos] = "0"
	}

	//	fmt.Println(dir)
	//	fmt.Println(board)
	// Part1

	for k, v := range board {
		if v != "0" {
			if !check(k, regions) {
				var r region
				r.pos = *NewSet()
				r.val = v
				visited := NewSet()

				i++
				s := NewStack()
				s.Push(k)
				for {
					p, err := s.Pop()
					if err != nil {
						if r.pos.Size() == 0 {
							r.area = 1
						} else {
							r.area = r.pos.Size()
						}
						regions[i] = r

						break
					}

					for i := 0; i < len(dir)/2; i++ {
						//						if valid(p, dir[i*2], j) {
						n := add(p, dir[i*2])
						if !visited.Contains(n) {
							if v == board[n] {
								r.pos.Add(n)
								s.Push(n)
								visited.Add(n)

								//							fmt.Println(board[add(p, d)])

							}
						}

						// } // else check for corner in board

					}

				}
			}
		}
	}

	// Perimeter bestimmen, wenn nur ein element -> vier Seiten
	for _, v := range regions {
		var perimeter, corner int
		if v.pos.Size() == 0 {
			perimeter = 4
			corner = 4
		} else {
			for _, e := range v.pos.List() {
				s := 4
				for i := 0; i < len(dir)/2; i++ {
					//					if valid(e, dir[i*2], j) {
					n := add(e, dir[i*2])
					if v.val == board[n] {
						s--
					}
					//					}

				}
				perimeter += s

				for i := 0; i < len(dir)/2; i++ {
					if v.val == board[add(e, dir[2*i])] && v.val == board[add(e, dir[(2*(i+1))%8])] && v.val != board[add(e, dir[(2*i+1)%8])] {
						corner++
					}
					if v.val != board[add(e, dir[2*i])] && v.val != board[add(e, dir[(2*(i+1))%8])] {
						corner++
					}
				}

			}
		}

		//		fmt.Println(v.val, v.area, corner)
		sum1 += v.area * perimeter

		sum2 += v.area * corner
	}
	//fmt.Println(regions)

	fmt.Println("Part1:", sum1)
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

func contains(slice []Coord, item Coord) bool {
	set := make(map[Coord]struct{}, len(slice))
	for _, s := range slice {
		set[s] = struct{}{}
	}

	_, ok := set[item]
	return ok
}

func check(pos Coord, regions map[int]region) bool {
	for _, v := range regions {
		if v.pos.Contains(pos) {
			return true
		}

	}
	return false
}
