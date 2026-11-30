package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"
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

	// initialize 2 slices
	//	var stones []int
	//	var blinks [][]int
	var stones = map[int]int{}
	var temp = map[int]int{}
	var sum1, sum2 int
	var part1 time.Time
	// Parse Input

	scanner := bufio.NewScanner(file)
	scanner.Split(bufio.ScanWords)

	for scanner.Scan() {
		s := scanner.Text()
		v, _ := strconv.Atoi(s)
		//		stones = append(stones, v)
		stones[v] = 1

	}
	//	blinks = append(blinks, stones)

	for i := 0; i < 75; i++ {
		//		var res []int
		//		stones = blinks[len(blinks)-1]
		//		for _, s := range stones {
		for s, c := range stones {
			if s >= 0 {
				v1, v2 := calc(s)
				temp[v1] += c
				temp[v2] += c
			}
		}
		for k := range stones {
			delete(stones, k)
		}

		for k, v := range temp {
			stones[k] = v
		}

		for k := range temp {
			delete(temp, k)
		}

		//			if v2 == -1 {
		//				res = append(res, v1)
		//			} else {
		//				res = append(res, v1, v2)
		//			}
		//		}
		//		blinks = append(blinks, res)
		//		fmt.Println(i, len(res))
		if i == 24 {
			part1 = time.Now()
			for k, v := range stones {
				if k >= 0 {
					sum1 += v
				}
			}
		}
		if i == 74 {
			for k, v := range stones {
				if k >= 0 {
					sum2 += v
				}
			}
		}
	}
	// fmt.Println(blinks)
	// Part1

	fmt.Println("Part1:", sum1)

	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")
	// Part2

	fmt.Println("Part2:", sum2)
	part2 := time.Now()
	fmt.Println(part2.UnixMilli()-start.UnixMilli(), "ms")
}

func even(i int) int {
	if i >= 1e18 {
		return 19
	}
	x, count := 10, 1
	for x <= i {
		x *= 10
		count++
	}

	return count
}

func digit(n int, d int) (int, int) {
	div := 1
	for i := 0; i < d/2; i++ {
		div *= 10
	}
	x1 := n / div
	x2 := n % div

	return x1, x2
}

func calc(s int) (int, int) {

	if s == 0 {
		return 1, -1
	} else if even(s)%2 == 0 {
		v1, v2 := digit(s, even(s))
		return v1, v2

	} else {
		return 2024 * s, -1
	}

}
