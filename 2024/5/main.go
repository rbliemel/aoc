package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"
	"regexp"
	"strconv"
	"strings"
)

func main() {

	var d1, d2, d3 [][]int
	var sum1, sum2 int
	var ordered bool

	// Parse CLI Parameter -> nur Argument 1 interessiert
	flag.Parse()
	filename := flag.Arg(0)

	// fmt.Println(filename)
	// read the file
	file, err := os.Open(filename)
	defer file.Close()

	// Fehlerbehandlung -> nur schauen ob file da
	if err != nil {
		fmt.Println(err)
		return
	}

	// Parse Input via regex

	scanner := bufio.NewScanner(file)
	p1 := regexp.MustCompile(`^\d+(\|\d+)*$`)
	p2 := regexp.MustCompile(`^\d+(,\d+)*$`)

	for scanner.Scan() {
		if p1.MatchString(scanner.Text()) {
			d1 = append(d1, convert(strings.Split(scanner.Text(), "|")))

		}
		if p2.MatchString(scanner.Text()) {
			d2 = append(d2, convert(strings.Split(scanner.Text(), ",")))
		}
	}

	// Part1

	for _, update := range d2 {
		ordered = true
		for _, por := range d1 {
			if contains(update, por[0]) && contains(update, por[1]) {
				if index(update, por[0]) > index(update, por[1]) {
					ordered = false
				}
			}
		}
		if ordered {
			sum1 += update[len(update)/2]
		} else {
			d3 = append(d3, update)
		}
	}

	fmt.Println("Part1:", sum1)
	// Part2

	for {
		var update []int
		if len(d3) == 0 {
			break
		}

		update, d3 = dequeue(d3)

		ordered = true
		for _, por := range d1 {
			if contains(update, por[0]) && contains(update, por[1]) {

				if index(update, por[0]) > index(update, por[1]) {

					ordered = false
					update[index(update, por[0])], update[index(update, por[1])] = update[index(update, por[1])], update[index(update, por[0])]
				}
			}
		}
		if ordered {
			sum2 += update[len(update)/2]
		} else {
			d3 = append(d3, update)
		}
	}

	fmt.Println("Part2:", sum2)
}

func convert(slice []string) []int {
	integers := make([]int, len(slice))
	for i, s := range slice {
		integers[i], _ = strconv.Atoi(s)
	}
	return integers
}

// generic function for comparable types (T could be int, string, ...)

func contains[T comparable](s []T, e T) bool {
	for _, v := range s {
		if v == e {
			return true
		}
	}
	return false
}

func index[T comparable](s []T, e T) int {
	for i, v := range s {
		if v == e {
			return i
		}
	}
	return -1
}

func dequeue[T any](slice []T) (T, []T) {
	var t T
	if len(slice) == 0 {
		return t, slice
	}
	return slice[0], slice[1:]
}
