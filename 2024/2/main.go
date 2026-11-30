package main

import (
	"bufio"
	"flag"
	"fmt"
	"log"
	"os"
	"strconv"
	"strings"
)

func main() {

	var data, invalid [][]int

	var sum1, sum2 int

	// Parse CLI Parameter -> nur Argument 1 interessiert

	flag.Parse()
	filename := flag.Arg(0)

	fmt.Println(filename)

	// read the file
	file, err := os.Open(filename)
	defer file.Close()

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		log.Fatal(err)
		return
	}

	// Parse Input

	scanner := bufio.NewScanner(file)

	for scanner.Scan() {
		strings := strings.Split(scanner.Text(), " ")
		integers := make([]int, len(strings))
		for i, s := range strings {
			integers[i], _ = strconv.Atoi(s)

		}

		data = append(data, integers)
	}

	// Part1

	for _, set := range data {
		//		fmt.Println(i, set, IsValid(set))
		if IsValid(set) {
			sum1 += 1
		} else {
			invalid = append(invalid, set)
		}
	}

	fmt.Println("Part1:", sum1)

	// Part2

	for _, set := range invalid {
		for j := range set {
			testset := make([]int, len(set))
			copy(testset, set)
			testset = remove(testset, j)
			if IsValid(testset) {
				//				fmt.Println(i, set, IsValid(testset))
				sum2 += 1
				break
			}
		}
	}

	fmt.Println("Part2:", sum1+sum2)

	// os.Stdout.Write(data)
}

func IsValid(slice []int) bool {
	// check direction
	const MIN = 1
	const MAX = 3
	var desc bool
	var valid bool = true
	if slice[1]-slice[0] < 0 {
		desc = true
	} else if slice[1]-slice[0] > 0 {
		desc = false
	} else {
		return false
	}

	if desc {
		for i := 1; i < len(slice); i++ {
			if slice[i-1]-slice[i] < MIN || slice[i-1]-slice[i] > MAX {
				valid = false
			}
		}
	} else {
		for i := 1; i < len(slice); i++ {
			if slice[i]-slice[i-1] < MIN || slice[i]-slice[i-1] > MAX {
				valid = false
			}
		}
	}
	return valid
}

// remove a element from a slice

func remove(slice []int, s int) []int {
	return append(slice[:s], slice[s+1:]...)
}
