package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"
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
				rot_squares[RotSquare{T, Tx, Ty, Txy}] = true
			}

		}
	}

	fmt.Println("Part1:", len(squares), time.Since(start))

	for p := range pos {
		T := pos[p]
		// look for adjacent pos
		for n := 1; n < i*2; n++ {
			for m := 1; m < i*2; m++ {
				TA := Coord{T.X + n, T.Y + m}
				if inmap(TA, trees) {
					//					// check other corners
					x, y := TA.X-T.X, TA.Y-T.Y
					TB := Coord{T.X - y, T.Y + x}
					if inmap(TB, trees) {
						TC := Coord{TB.X + x, TB.Y + y}
						//						fmt.Println(T, TA, TB, TC)
						if inmap(TC, trees) {
							rot_squares[RotSquare{T, TA, TB, TC}] = true
						}
					}
				}
			}
		}
	}

	fmt.Println("Part2:", len(rot_squares), time.Since(start))

}
