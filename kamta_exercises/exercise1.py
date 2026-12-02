class Exercises:

    def ex1(self):

        def quadratic(a, b, c):
            if a == 0:
                print("No quadratic equation")
                return

            delta = b**2 - 4*a*c

            if delta > 0:
                return (-b - delta**0.5)/(2*a), (-b + delta**0.5)/(2*a)

            elif delta == 0:
                return -b/(2*a)

            else:
                print("Complex solutions")
                

        print(quadratic(0, 2, 3))
        print(quadratic(1, 0, 5))
        print(quadratic(1, -2, 1))


    def ex2(self):

        def recaman(x):
            s = []
            n = 0
            a = 0

            while n < x:
                if a - n > 0 and (a - n) not in s:
                    a = a - n
                else:
                    a = a + n

                s.append(a)
                n += 1

            return s

        print(recaman(5))


    def ex3(self):

        mylist = [1, -99, 89, 0, 234, 77, -748, 11]

        print(sorted(mylist, reverse=True))


    def ex4(self):

        list1 = [1, 30, 7, 8, 5, 25, 10, 14, 1, 450]
        list2 = [2, 45, 5, 8, 450, 2, 12, 18, 1]

        s1 = set(list1)
        s2 = set(list2)

        list3 = list(s1.intersection(s2))

        print(list3)


    def ex5(self):

        def factors(number):
            return [
                (i, number // i)
                for i in range(1, int(number**0.5) + 1)
                if number % i == 0
            ]

        print(factors(20))
        print(factors(5))


   
    def ex6(self):

        numbers = []

        for i in range(1000):
            if i % 3 == 0:
                numbers.append(i)

        print(numbers)

    def ex7(self):

        def palindrome(p):
            p = p.lower()
            p = p.replace(" ", "")
            return p == p[::-1]

        print(palindrome("Radar"))
        print(palindrome("Le vel"))
        print(palindrome("level"))
        print(palindrome("Hello"))

    def ex8(self):

        def most_common(s):
            text = s.lower()
            result = [(char, text.count(char)) for char in set(text)]

            return max(result, key=lambda item: item[1])

        print(most_common("banana"))
        print(most_common("Kamta"))


    def ex9(self):

        def sieve(N):
            is_prime = [True] * (N + 1)
            is_prime[0] = False
            is_prime[1] = False

            for number in range(2, int(N**0.5) + 1):
                if is_prime[number]:
                    for i in range(number * number, N + 1, number):
                        is_prime[i] = False

            return [x for x in range(2, N + 1) if is_prime[x]]

        primes = sieve(101)
        print(primes)



if __name__ == "__main__":

    exercises = Exercises()

    exercises.ex1()
    exercises.ex2()
    exercises.ex3()
    exercises.ex4()
    exercises.ex5()
    exercises.ex6()
    exercises.ex7()
    exercises.ex8()
    exercises.ex9()