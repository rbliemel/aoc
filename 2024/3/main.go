package main

import (
	"flag"
	"fmt"
	"os"
	"regexp"
	"strconv"
)

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)

	// fmt.Println(filename)
	// read the file
	file, err := os.ReadFile(filename)

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}

	// initialize 2 slices

	// Parse Input
	var sum1, sum2 int
	data := string(file)
	data = "do()" + data + "don" + "'" + "t()"
	p1 := regexp.MustCompile(`mul\((\d{1,3}),(\d{1,3})\)`)
	// multiline notwendig mit (?s)
	p2 := regexp.MustCompile(`(?s)do\(\)(.+?)don\'t\(\)`)

	instructions := p1.FindAllStringSubmatch(data, -1)

	for _, i := range instructions {

		sum1 += convert(i[1]) * convert(i[2])
	}

	validinstructions := p2.FindAllString(data, -1)

	for _, i := range validinstructions {
		instructions := p1.FindAllStringSubmatch(i, -1)

		for _, i := range instructions {
			//			fmt.Println(i[1], i[2])
			sum2 += convert(i[1]) * convert(i[2])
		}

	}

	// Part1
	fmt.Println("Part1:", sum1)
	// Part2

	fmt.Println("Part2:", sum2)
}

func convert(s string) int {
	i, _ := strconv.Atoi(s)
	return i
}
