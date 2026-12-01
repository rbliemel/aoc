package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)
	fmt.Println(filename)
	// read the file

	file, err := os.Open(filename)

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}

	defer file.Close()

	var dials []int
	// Parse Input

	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		//	fmt.Println(scanner.Text())
		line := scanner.Text()
		num, _ := strconv.Atoi(line[1:])
		if strings.HasPrefix(line, "L") {
			num = num * (-1)
		}
		dials = append(dials, num)
	}

	// errorhandling
	if err := scanner.Err(); err != nil {
		fmt.Println("scan failed: %w", err)
		return
	}

	st := 50
	sum := 0

	for _, dial := range dials {
		st = st + dial
		if st%100 == 0 {
			fmt.Println(dial)
			sum = sum + 1
		}
	}

	fmt.Println("Part1:", sum)

	// Part2

	//	fmt.Println("Part2:", sum2)

	// os.Stdout.Write(data)
}
