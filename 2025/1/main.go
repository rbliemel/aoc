package main

import (
	"bufio"
	"flag"
	"fmt"
	"strconv"
	"strings"

	//	"math"
	"os"
	//	"regexp"
	//	"sort"
	//	"strconv"
)

func main() {
	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)
	fmt.Println(filename)
	// read the file

	file, err := os.Open(filename)
	defer file.Close()

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}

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
