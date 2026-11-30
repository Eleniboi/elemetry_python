
package main

import "fmt"

func fibonacci(num1 int, num2 int, count int) {

    // 1. Base case: Stop after 20 iterations
    if count <= 0 {
        return
    }
    // 2. Calculate the next Fibonacci number
    fiboNum := num1 + num2

    // 3. Print the number
    fmt.Println(fiboNum)

    // 4. Update the numbers
    num1 = num2
    num2 = fiboNum

    // 5. Increase the counter
    count--

    // 6. Recursive call
    fibonacci(num1, num2, count)
}

func main() {
    fibonacci(0, 1, 20)
}
