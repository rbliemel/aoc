package main

import (
	"bufio"
	"cmp"
	"flag"
	"fmt"
	"os"
	"slices"
	"time"
)

type Coord struct {
	X int
	Y int
}

type Square struct {
	P Coord
	L int
}

type RotSquare struct {
	P1, P2, P3, P4 Coord
}

func inmap(P Coord, m map[Coord]bool) bool {
	if _, ok := m[P]; ok {
		return true
	}
	return false
}

func sort(C []Coord) []Coord {
	slices.SortFunc(C, func(a, b Coord) int {
		if c := cmp.Compare(a.X, b.X); c != 0 {
			return c
		}
		return cmp.Compare(a.Y, b.Y)
	})
	return C
}

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)
	start := time.Now()

	file, err := os.Open(filename)
	if err != nil {
		fmt.Println(err)
		return
	}
	defer file.Close()

	var trees = map[Coord]bool{}
	var squares = map[Square]bool{}
	var rot_squares = map[RotSquare]bool{}

	i := 0
	// Parse Input / fill map with tree pos
	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		line := scanner.Text()
		for j := range len(line) {
			if line[j] == 35 {
				_, ok := trees[Coord{j, i}]
				if !ok {
					trees[Coord{j, i}] = true
				}
			}
		}
		i++

	}
	// errorhandling
	if err := scanner.Err(); err != nil {
		fmt.Println("scan failed: %w", err)
		return
	}
	// genereate the keys for further proc
	pos := make([]Coord, 0, len(trees))
	for k := range trees {
		pos = append(pos, k)
	}

	// check loop
	for p := range pos {
		T := pos[p]
		l := 0
		if T.X >= T.Y {
			l = i - T.X
		} else {
			l = i - T.Y
		}
		for n := 1; n <= l; n++ {
			Tx := Coord{T.X + n, T.Y}
			Ty := Coord{T.X, T.Y + n}
			Txy := Coord{T.X + n, T.Y + n}
			if inmap(Tx, trees) && inmap(Ty, trees) && inmap(Txy, trees) {
				squares[Square{T, n}] = true
			}

		}
	}

	fmt.Println("Part1:", len(squares), time.Since(start))

	start2 := time.Now()

	for p1 := range pos {
		T := pos[p1]
		for p2 := p1 + 1; p2 < len(pos); p2++ {
			TA := pos[p2]
			if T != TA {
				x, y := TA.X-T.X, TA.Y-T.Y
				TB := Coord{T.X - y, T.Y + x}
				if inmap(TB, trees) {
					TC := Coord{TB.X + x, TB.Y + y}
					if inmap(TC, trees) {
						c := []Coord{T, TA, TB, TC}
						s := sort(c)
						rot_squares[RotSquare{s[0], s[1], s[2], s[3]}] = true
					}
				}
			}
		}
	}

	fmt.Println("Part2:", len(rot_squares), time.Since(start2))

}
