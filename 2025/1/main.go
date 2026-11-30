package main

import (
	"bufio"
	"flag"
	"fmt"
	"math"
	"os"
	"regexp"
	"sort"
	"strconv"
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

	// Parse Input

	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		fmt.Print(scanner.Text())

		// regexsplit + typeconversion
	//	i1, _ := strconv.Atoi(ws.Split(scanner.Text(), -1)[0])
	//	i2, _ := strconv.Atoi(ws.Split(scanner.Text(), -1)[1])
	//	s1 = append(s1, i1)
	//	s2 = append(s2, i2)
	}


	fmt.Println("Part1:")

	// Part2

	//	fmt.Println("Part2:", sum2)

	// os.Stdout.Write(data)
}

package main

import (
	"bufio"
	"flag"
	"fmt"
	"math"
	"os"
	"regexp"
	"sort"
	"strconv"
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

	// initialize 2 slices
	s1 := []int{}
	s2 := []int{}
	sum1 := 0
	sum2 := 0

	// Parse Input

	scanner := bufio.NewScanner(file)
	ws := regexp.MustCompile(`\s+`)
	for scanner.Scan() {
		//		fmt.Print(scanner.Text())

		// regexsplit + typeconversion
		i1, _ := strconv.Atoi(ws.Split(scanner.Text(), -1)[0])
		i2, _ := strconv.Atoi(ws.Split(scanner.Text(), -1)[1])
		s1 = append(s1, i1)
		s2 = append(s2, i2)
	}

	// Part1

	sort.Ints(s1)
	sort.Ints(s2)

	for i := range s1 {
		// type conversion wegen nicht int version von abs funktion definieren wollen
		sum1 += int(math.Abs(float64(s1[i]) - float64(s2[i])))
	}

	fmt.Println("Part1:", sum1)

	// Part2

	for _, v1 := range s1 {
		for _, v2 := range s2 {
			if v1 == v2 {
				sum2 += v1
			}
		}

	}

	fmt.Println("Part2:", sum2)

	// os.Stdout.Write(data)
}
