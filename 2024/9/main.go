package main

import (
	"bufio"
	"flag"
	"fmt"
	"os"
	"strconv"
	"time"
)

type quad struct {
	//	p  int // pointer
	id int // id; positive if file; -1 if space
	bs int // block_size
}

var sum int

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

	// initialize
	var l []quad
	var i int

	// Parse Input

	scanner := bufio.NewScanner(file)
	scanner.Split(bufio.ScanBytes)
	for scanner.Scan() {

		var r quad
		b := scanner.Bytes()
		// bytes -> string -> (ascii) -> int
		c, _ := strconv.Atoi(string(b))
		if i%2 == 0 {
			//			r.p = i
			r.id = i / 2
			r.bs = c
		} else {
			//			r.p = i
			r.id = -1
			r.bs = c
		}

		l = append(l, r)
		i++
		sum += c
		//		fmt.Println(b, b[0], i)
	}

	//	show(l)

	// Part1

	fmt.Println("Part1:", order(l, sum))
	part1 := time.Now()
	fmt.Println(part1.UnixMilli()-start.UnixMilli(), "ms")
	// Part2

	fmt.Println("Part2:", order2(l, sum))
	part2 := time.Now()
	fmt.Println(part2.UnixMilli()-start.UnixMilli(), "ms")
}

func show(l []quad) {
	for _, v := range l {
		if v.id >= 0 {
			for j := 0; j < v.bs; j++ {
				fmt.Print(v.id)
			}
		} else {
			for j := 0; j < v.bs; j++ {
				fmt.Print(".")

			}
		}
	}
	fmt.Println()
}

func order(l []quad, c int) int {
	var sum int
	fs_t := make([]int, c)
	fs_s := make([]int, c)
	var cs int
	//	var cf,cb int

	// init filesystem source
	for _, v := range l {
		for i := cs; i < cs+v.bs; i++ {
			fs_s[i] = v.id
		}
		cs += v.bs
	}
	c--
	//	fmt.Println(fs_s)
	for i := range fs_s {

		if fs_s[i] == -1 {
			for j := c; c > i; j-- {
				if fs_s[j] != -1 {
					fs_t[i] = fs_s[j]
					c--
					break
				} else {
					c--
				}

			}

		} else {
			fs_t[i] = fs_s[i]
		}
		if i == c {
			break
		}
	}

	for i := range fs_t {
		sum += i * fs_t[i]
	}
	return sum
}

func order2(l []quad, c int) int {
	var sum int
	var tmp1, tmp2 quad
	var id, tid int
	var cs int
	//	var cf,cb int

	//	fmt.Println(l)
	//	fmt.Println(r)

	// last id
	for i := len(l) - 1; i > 0; i++ {
		if l[i].id != 1 {
			//			fmt.Println(l[i].id)
			id = l[i].id
			break
		}
	}

	for i := id; i > 0; i-- {
		tid = Index(l, i)

		for j, v := range l {
			if v.id == -1 {
				//				fmt.Println(tid)
				if j > tid {
					break
				}
				if v.bs == l[tid].bs {
					//					fmt.Println(i, "Hit.even")
					l[j], l[tid] = l[tid], l[j]
					break
				}
				if v.bs > l[tid].bs {
					//					fmt.Println(i, "Hit.smaller")

					tmp1.bs = v.bs - l[tid].bs
					tmp1.id = -1
					tmp2.bs = l[tid].bs
					tmp2.id = -1
					//					fmt.Println(l)
					l[j] = l[tid]
					l[tid] = tmp2
					//					fmt.Println(l)
					//					l[j], l[Index(l, id)] = l[Index(l, id)], l[j]
					l = append(l[:j+1], append([]quad{tmp1}, l[j+1:]...)...)
					//					fmt.Println(l)
					break

				}
			}
		}

		//		fmt.Println(i, l)
	}

	// init filesystem source

	var fs_s []int
	for _, v := range l {

		for i := cs; i < cs+v.bs; i++ {
			fs_s = append(fs_s, 0)
			if v.id != -1 {
				fs_s[i] = v.id
			} else {
				fs_s[i] = 0
			}

		}
		cs += v.bs
	}
	c--
	//	fmt.Println(fs_s)
	for i := range fs_s {
		sum += i * fs_s[i]
	}
	return sum
}

func reverse[T any](original []T) (reversed []T) {
	reversed = make([]T, len(original))
	copy(reversed, original)

	for i := len(reversed)/2 - 1; i >= 0; i-- {
		tmp := len(reversed) - 1 - i
		reversed[i], reversed[tmp] = reversed[tmp], reversed[i]
	}

	return reversed
}

// Index returns the index of the first occurrence of v in s,
// or -1 if not present.
func Index(s []quad, v int) int {
	for i := range s {
		if v == s[i].id {
			return i
		}
	}
	return -1
}
