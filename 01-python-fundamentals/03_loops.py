tasks = ["Learn Python", "Build API", "Learn Docker"]

for index, task in enumerate(tasks, start=1):
    print(index, task)

count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1

for number in range(1, 6):
    if number == 3:
        continue
    if number == 5:
        break
    print(number)

# Practice: print even numbers from 1 to 50.
