package main

import (
	//	"bufio"
	//	"cmp"
	"cmp"
	"flag"
	"fmt"
	"os"

	"slices"
	//	"strconv"
	"time"
)

type WP struct {
	Char  byte
	Value int
}

func distance(x int, y int, b int) int {
	if x == y {
		return b
	} else if x > y {
		return (b - x) + y
	} else {
		return y - x
	}
}

func loop(s []WP, m map[byte]int, b byte, d int) int {
	for i := range len(s) {
		c := s[i].Char
		d = d + distance(m[b], m[c], 6)
		b = c
	}
	return d
}

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)
	fmt.Println(filename)
	// read the file
	start := time.Now()

	file, err := os.ReadFile(filename)
	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}
	// 	defer file.Close()

	wp := map[byte]int{
		114: 0,
		111: 1,
		121: 2,
		103: 3,
		98:  4,
		118: 5,
	}

	// Parse Input
	data := string(file)

	steps := make([]WP, 0, len(data))

	for i := range len(data) {
		steps = append(steps, WP{data[i], wp[data[i]]})
	}

	d := loop(steps, wp, 114, 0)
	fmt.Println("Part1:", d, time.Since(start))
	// sort by value - again

	slices.SortFunc(steps, func(a, b WP) int {
		if a.Value == 0 {
			a.Value = a.Value + 6
		}
		if b.Value == 0 {
			b.Value = b.Value + 6
		}
		if a.Value != b.Value {
			return b.Value - a.Value
		}
		return cmp.Compare(b.Char, a.Char)
	})

	d2 := loop(steps, wp, 114, 0)

	fmt.Println("Part2:", d2, time.Since(start))

}
