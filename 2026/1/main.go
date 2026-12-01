package main

import (
	"bufio"
	"cmp"
	"flag"
	"fmt"
	"os"
	"slices"
	"strconv"
	"time"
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

	start := time.Now()
	parts := make(map[string]int)

	// Parse Input
	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		line := scanner.Text()
		// create map
		_, ok := parts[line]
		if !ok {
			parts[line] = 1
		} else {
			parts[line]++
		}

	}

	// errorhandling
	if err := scanner.Err(); err != nil {
		fmt.Println("scan failed: %w", err)
		return
	}

	//create slice with map key value pairs; use a struct

	type kv struct {
		key   string
		value int
	}

	pairs := make([]kv, 0, len(parts))

	for k, v := range parts {
		pairs = append(pairs, kv{k, v})
	}

	// sort by value and fallback to sort by key cmp function because of strings

	slices.SortFunc(pairs, func(a, b kv) int {
		if a.value != b.value {
			return b.value - a.value
		}
		return cmp.Compare(b.key, a.key)
	})

	prod1, prod2 := 1, 1

	for i := 0; i < 3; i++ {
		j := len(pairs) - i - 1

		num1, _ := strconv.Atoi(pairs[i].key)
		num2, _ := strconv.Atoi(pairs[j].key)
		prod1 = prod1 * num1
		prod2 = prod2 * num2
	}
	fmt.Println("Part1:", prod1, time.Since(start))
	fmt.Println("Part2:", prod2, time.Since(start))

}
