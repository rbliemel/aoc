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

	// declare slice of int slices

	var data [][]int
	var sum1 int
	var e int
	// Parse Input

	scanner := bufio.NewScanner(file)

	p := regexp.MustCompile(`\d+`)

	for scanner.Scan() {
		d := convert(p.FindAllString(scanner.Text(), -1))
		data = append(data, d)
	}

	// Part1

	for _, exp := range data {
		var queue []int
		// first operand goes in the queue
		queue = append(queue, exp[1])

		for i := 2; i < len(exp); i++ {
			var queue_t []int
			for {
				// if queue empty break
				if len(queue) == 0 {
					break
				}
				e, queue = dequeue(queue)
				t1 := exp[i] * e
				t2 := exp[i] + e
				// Part 2 comment for part1	see below
				t3 := exp[i] + e*lenInt(exp[i])
				// if last iteration do some checks
				if i == len(exp)-1 {
					if t1 == exp[0] || t2 == exp[0] || t3 == exp[0] {
						sum1 += exp[0]
						break
					}
				}

				queue_t = append(queue_t, t1, t2, t3)

				//				fmt.Println(len(exp), i, e, exp[i], queue_t)
			}
			queue = append(queue, queue_t...)
		}

		//		fmt.Println(exp, queue)
	}

	fmt.Println("Part1/2:", sum1)
	part1 := time.Now()
	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")

}

func convert(slice []string) []int {
	integers := make([]int, len(slice))
	for i, s := range slice {
		integers[i], _ = strconv.Atoi(s)
	}
	return integers
}

func dequeue[T any](slice []T) (T, []T) {
	var t T
	if len(slice) == 0 {
		return t, slice
	}
	return slice[0], slice[1:]
}

// check digits of int via loop multiply by 10 until value bigger than input return the count / x
func lenInt(i int) int {
	if i >= 1e18 {
		return 1e18
	}
	x, count := 10, 1
	for x <= i {
		x *= 10
		count++
	}
	return x
}
