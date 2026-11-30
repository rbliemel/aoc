package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"
	"regexp"
	"strconv"
	"time"
)

// we neeed a set

type tuple struct {
	x, y int
}

func main() {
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
	var i, sum1, sum2 int
	var v []int
	var vl [][]int
	// Parse Input

	scanner := bufio.NewScanner(file)
	p1 := regexp.MustCompile(`Button A: X\+(\d+), Y\+(\d+).*`)
	p2 := regexp.MustCompile(`Button B: X\+(\d+), Y\+(\d+).*`)
	p3 := regexp.MustCompile(`Prize: X=(\d+), Y=(\d+).*`)

	for scanner.Scan() {
		var line []string
		s := scanner.Text()

		if len(s) > 0 {
			i++
			line = p1.FindStringSubmatch(s)
			if len(line) > 0 {
				l1, _ := strconv.Atoi(line[1])
				l2, _ := strconv.Atoi(line[2])
				v = append(v, l1, l2)

			}
			line = p2.FindStringSubmatch(s)

			if len(line) > 0 {
				l1, _ := strconv.Atoi(line[1])
				l2, _ := strconv.Atoi(line[2])
				v = append(v, l1, l2)
			}
			line = p3.FindStringSubmatch(s)
			if len(line) > 0 {
				l1, _ := strconv.Atoi(line[1])
				l2, _ := strconv.Atoi(line[2])
				v = append(v, l1, l2)
			}

			if i == 3 {
				vl = append(vl, v)
				i = 0
				v = nil
			}
		}

	}

	// Part1
	// 	fmt.Println(vl)
	for i := 0; i < len(vl); i++ {
		c := (vl[i])
		//		check for

		d := c[0]*c[3] - c[2]*c[1]
		d1 := c[4]*c[3] - c[2]*c[5]
		d2 := c[0]*c[5] - c[4]*c[1]

		x := d1 / d
		y := d2 / d

		if x <= 100 && y <= 100 && x >= 0 && y >= 0 {

			if x*c[0]+y*c[2] == c[4] && x*c[1]+y*c[3] == c[5] {
				sum1 += 3*x + y
			}

		}
	}
	// Part 2
	for i := 0; i < len(vl); i++ {
		c := (vl[i])
		//		check for
		c[4] += 10000000000000
		c[5] += 10000000000000
		d := c[0]*c[3] - c[2]*c[1]
		d1 := c[4]*c[3] - c[2]*c[5]
		d2 := c[0]*c[5] - c[4]*c[1]

		x := d1 / d
		y := d2 / d

		if x >= 0 && y >= 0 {

			if x*c[0]+y*c[2] == c[4] && x*c[1]+y*c[3] == c[5] {
				//			fmt.Println(c)
				sum2 += 3*x + y
			}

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

func convert(slice []string) []int {
	integers := make([]int, len(slice))
	for i, s := range slice {
		integers[i], _ = strconv.Atoi(s)
	}
	return integers
}
