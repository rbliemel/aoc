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

type robot struct {
	x, y, vx, vy int
}

func main() {
	var i, x, y, q1, q2, q3, q4, d int
	var rbl, ral []robot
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

	if filename == "test" {
		x = 11
		y = 7
	}
	if filename == "input" {
		x = 101
		y = 103
	}

	// initialize 2 slices

	// Parse Input

	p := regexp.MustCompile(`(\d+),(\d+) v=(\-*\d+),(\-*\d+)`)

	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		var r robot
		line := scanner.Text()

		m := p.FindStringSubmatch(line)
		r.x, _ = strconv.Atoi(m[1])
		r.y, _ = strconv.Atoi(m[2])
		r.vx, _ = strconv.Atoi(m[3])
		r.vy, _ = strconv.Atoi(m[4])
		rbl = append(rbl, r)
	}

	// Part 1

	for _, r := range rbl {
		r.x = (r.x + (r.vx*100)%x) % x
		r.y = (r.y + (r.vy*100)%y) % y
		if r.x < 0 {
			r.x += x
		}
		if r.y < 0 {
			r.y += y
		}

		ral = append(ral, r)
	}

	for _, e := range ral {
		if e.x < x/2 && e.y < y/2 {
			q1++
		} else if e.x < x/2 && e.y > y/2 {
			q2++
		} else if e.x > x/2 && e.y < y/2 {
			q3++
		} else if e.x > x/2 && e.y > y/2 {
			q4++
		}

	}

	fmt.Println("Part1:", q1*q2*q3*q4)
	part1 := time.Now()
	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")
	// Part2

	for {
		d = 0
		i++
		for _, r := range rbl {
			r.x = (r.x + (r.vx*i)%x) % x
			r.y = (r.y + (r.vy*i)%y) % y
			if r.x < 0 {
				r.x += x
			}
			if r.y < 0 {
				r.y += y
			}

			ral = append(ral, r)
		}

		for _, e1 := range ral {
			for _, e2 := range ral {
				d += delta(e1, e2)
			}

		}
		// low distance from each other -> low entropy
		if d < 400000000 {
			fmt.Println(i, d)
			break
		}
		ral = nil

	}

	fmt.Println("Part2:", i)
	part2 := time.Now()
	fmt.Println(part2.UnixMilli()-start.UnixMilli(), "ms")
}

func delta(r1 robot, r2 robot) int {
	return (r1.x-r2.x)*(r1.x-r2.x) + (r1.y-r2.y)*(r1.y-r2.y)
}
